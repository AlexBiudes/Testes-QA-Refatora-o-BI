import os
import json
import sys
from google.cloud import bigquery
from google.api_core.exceptions import GoogleAPIError

def load_static_model_info(path):
    if not os.path.exists(path):
        print(f"❌ Arquivo {path} não encontrado.")
        return None
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"❌ Erro ao ler {path}: {e}")
        return None

def get_bq_table_name(pbi_name):
    # Dicionário de exceções conhecidas (caso existam)
    special_mappings = {
        "dCalendario": "DCALENDARIO",
        "d_mascara_dfc": "D_MASCARA_DFC",
        "d_mascara_ativo_BL": "D_MASCARA_ATIVO_BL",
        "d_mascara_passivo_bl": "D_MASCARA_PASSIVO_BL",
        "d_mascara_passivo_pl_teste": "D_MASCARA_PASSIVO_PL_TESTE",
        "d_mascara_ebitda": "D_MASCARA_EBITDA",
        "d_plano_dre": "D_PLANO_DRE",
        "d_mascara_DRE": "D_MASCARA_DRE",
        "d_lojas_mcd": "D_LOJAS_MCD",
        "dlogo_cliente": "DLOGO_CLIENTE",
        "dcolaboradores": "DCOLABORADORES",
        "balancetenew": "BALANCETENEW"
    }
    
    table_upper = special_mappings.get(pbi_name, pbi_name.upper())
    return f"bi-performance.BI_PROD.{table_upper}"

def run_integrity_query(client, from_bq, from_col, to_bq, to_col):
    # Query para contar órfãos e trazer alguns exemplos
    query = f"""
    SELECT 
      COUNT(DISTINCT f.`{from_col}`) as total_orphans,
      ARRAY_AGG(DISTINCT f.`{from_col}` IGNORE NULLS LIMIT 5) as example_orphans
    FROM `{from_bq}` f
    LEFT JOIN `{to_bq}` d ON f.`{from_col}` = d.`{to_col}`
    WHERE d.`{to_col}` IS NULL AND f.`{from_col}` IS NOT NULL
    """
    try:
        query_job = client.query(query)
        results = list(query_job.result())
        if results:
            row = results[0]
            return True, row.total_orphans, row.example_orphans, None
    except GoogleAPIError as e:
        return False, 0, [], str(e)
    except Exception as e:
        return False, 0, [], str(e)

def test_table_exists(client, table_bq):
    query = f"SELECT 1 FROM `{table_bq}` LIMIT 1"
    try:
        client.query(query).result()
        return True, None
    except GoogleAPIError as e:
        return False, str(e)
    except Exception as e:
        return False, str(e)

def main():
    print("==================================================")
    print("🔍 Auditor de Integridade referencial - BigQuery")
    print("==================================================")
    
    # Inicializa cliente BigQuery (usa credenciais do ambiente local)
    try:
        client = bigquery.Client()
        print("✅ Cliente BigQuery inicializado com sucesso!")
    except Exception as e:
        print(f"❌ Falha ao inicializar o cliente BigQuery. Verifique se está autenticado no terminal via gcloud.\nDetalhe: {e}")
        sys.exit(1)
        
    script_dir = os.path.dirname(os.path.abspath(__file__))
    model_info_path = os.path.abspath(os.path.join(script_dir, "..", "..", "Extração geral POWERBI", "static_model_info.json"))
    
    print(f"Carregando metadados de: {model_info_path}")
    model_data = load_static_model_info(model_info_path)
    if not model_data:
        sys.exit(1)
        
    relationships = model_data.get("relationships", [])
    print(f"Encontrados {len(relationships)} relacionamentos no modelo estático.\n")
    
    # 1. Validar existência das tabelas principais primeiro
    checked_tables = {}
    print("⌛ Testando conexões e existências das tabelas no BigQuery...")
    
    # Listar tabelas únicas envolvidas
    unique_tables = set()
    for rel in relationships:
        if rel.get("isActive", False):
            unique_tables.add(rel["fromTable"])
            unique_tables.add(rel["toTable"])
            
    for tbl in sorted(unique_tables):
        bq_name = get_bq_table_name(tbl)
        exists, err = test_table_exists(client, bq_name)
        checked_tables[tbl] = {
            "bq_name": bq_name,
            "exists": exists,
            "error": err
        }
        status = "🟢 EXISTE" if exists else "🔴 FALHOU/NÃO EXISTE"
        print(f"  - Tabela '{tbl}' ➔ `{bq_name}`: {status}")
        
    print("\n⌛ Iniciando checagem de Integridade Referencial (Dados Órfãos)...")
    
    success_count = 0
    warning_count = 0
    error_count = 0
    
    for rel in relationships:
        if not rel.get("isActive", False):
            continue
            
        from_tbl = rel["fromTable"]
        to_tbl = rel["toTable"]
        from_col = rel["fromColumn"]
        to_col = rel["toColumn"]
        
        # Verificar se ambas tabelas existem
        if not checked_tables.get(from_tbl, {}).get("exists") or not checked_tables.get(to_tbl, {}).get("exists"):
            print(f"⚠️  Relacionamento ignorado (tabela inexistente): {from_tbl}[{from_col}] ➔ {to_tbl}[{to_col}]")
            error_count += 1
            continue
            
        from_bq = checked_tables[from_tbl]["bq_name"]
        to_bq = checked_tables[to_tbl]["bq_name"]
        
        print(f"🔗 Validando: {from_tbl}[{from_col}] ➔ {to_tbl}[{to_col}]...")
        ok, total_orphans, examples, err = run_integrity_query(client, from_bq, from_col, to_bq, to_col)
        
        if not ok:
            print(f"  ❌ Erro na query: {err}")
            error_count += 1
        elif total_orphans > 0:
            print(f"  🔴 AVISO: Encontrados {total_orphans} valores órfãos na tabela fato.")
            print(f"     Exemplos de valores ausentes em {to_tbl}: {examples}")
            warning_count += 1
        else:
            print(f"  🟢 100% íntegro (Zero órfãos)")
            success_count += 1
            
    print("\n==================================================")
    print("📊 RESUMO DA AUDITORIA DE INTEGRIDADE")
    print("==================================================")
    print(f"🟢 Integridade Ok: {success_count}")
    print(f"🔴 Com divergências/órfãos: {warning_count}")
    print(f"❌ Erros de Execução/Modelagem: {error_count}")
    print("==================================================")

if __name__ == "__main__":
    main()
