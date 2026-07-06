import os
from google.cloud import bigquery

def main():
    if not os.environ.get("GOOGLE_APPLICATION_CREDENTIALS"):
        os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "c:\\Users\\alex.biudes\\Desktop\\Documentação\\MCP\\3telas\\gcp_key.json"
        
    client = bigquery.Client()
    
    haikar_cnpjs = [
        '36774442000132', '02141477115', '00066871000299', '36774442000302',
        '01208816000178', '43204337000123', '08714253000139', '09534517000135',
        '36774442000485', '36774442000213', '10686203000137', '00066871000108',
        '00066871000370', '02247567000192', '41156954000175', '10871095000172'
    ]
    cnpjs_str = ", ".join([f"'{c}'" for c in haikar_cnpjs])
    data = "2026-05"
    
    # 1. Consolidado (Grupo Haikar - all CNPJs)
    query_consolidado = f"""
    SELECT descricao, grupo_contabil, SUM(vlr) as total_vlr, MIN(ordem) as min_ordem
    FROM `bi-performance.BI_QA.VIZ_DFC_COMPLETA`
    WHERE cnpj IN ({cnpjs_str}) AND data = '{data}'
    GROUP BY descricao, grupo_contabil
    ORDER BY min_ordem
    """
    
    # 2. Haikar Matriz (00066871000108)
    query_matriz = f"""
    SELECT descricao, grupo_contabil, SUM(vlr) as total_vlr, MIN(ordem) as min_ordem
    FROM `bi-performance.BI_QA.VIZ_DFC_COMPLETA`
    WHERE cnpj = '00066871000108' AND data = '{data}'
    GROUP BY descricao, grupo_contabil
    ORDER BY min_ordem
    """
    
    try:
        print("=== CONSOLIDADO DFC (Grupo Haikar - Maio/2026) ===")
        print(f"{'Ordem':<5} | {'Descricao':<35} | {'Grupo Contabil':<40} | {'Sum(Vlr)':<15}")
        print("-" * 105)
        for r in client.query(query_consolidado).result():
            print(f"{r.min_ordem:<5} | {r.descricao:<35} | {r.grupo_contabil:<40} | {r.total_vlr:,.2f}")
            
        print("\n=== MATRIZ DFC (Haikar Veículos Ltda - Maio/2026) ===")
        print(f"{'Ordem':<5} | {'Descricao':<35} | {'Grupo Contabil':<40} | {'Sum(Vlr)':<15}")
        print("-" * 105)
        for r in client.query(query_matriz).result():
            print(f"{r.min_ordem:<5} | {r.descricao:<35} | {r.grupo_contabil:<40} | {r.total_vlr:,.2f}")
            
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()
