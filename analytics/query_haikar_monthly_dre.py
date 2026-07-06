import os
from google.cloud import bigquery

def main():
    if not os.environ.get("GOOGLE_APPLICATION_CREDENTIALS"):
        os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "c:\\Users\\alex.biudes\\Desktop\\Documentação\\MCP\\3telas\\gcp_key.json"
        
    client = bigquery.Client()
    cnpj = "00066871000108" # HAIKAR VEICULOS LTDA
    
    query = f"""
    SELECT 
      data,
      descricao,
      SUM(vlr) as total_vlr
    FROM `bi-performance.BI_QA.VIZ_BALANCETE_AUTO_BI_NEW`
    WHERE cnpj = '{cnpj}' AND data IN ('2026-01', '2026-02', '2026-03', '2026-04', '2026-05', '2026-06')
    GROUP BY data, descricao
    ORDER BY data, descricao
    """
    
    # Store results in a nested structure
    results = {}
    for row in client.query(query).result():
        month = row.data
        desc = row.descricao
        vlr = row.total_vlr
        if month not in results:
            results[month] = {}
        results[month][desc] = vlr
        
    months = sorted(list(results.keys()))
    print("Months found:", months)
    
    # Let's list some key descriptions we want to check
    keys = [
        "receita bruta",
        "Deduções da Receita Bruta",
        "DRE_Imp_Incidentes_Sobre_Receita",
        "dre_Receita_liquida",
        "Custo dos Produtos Vendidos",
        "DRE_Lucro_bruto",
        "DRE_Desp_Gastos_Gerais",
        "DRE_Desp_Operacionais_Despesas_comerciais",
        "DRE_Desp_Operacionais_Despesas_com_pessoal_Salarios_ordenados",
        "DRE_Desp_Operacionais_Despesas_com_pessoal_Beneficios",
        "DRE_Desp_Operacionais_Despesas_com_pessoal_Impostos",
        "DRE_Desp_Operacionais_Despesas_com_pessoal_Provisoes",
        "DRE_Desp_Operacionais_Despesas_administrativas",
        "DRE_Desp_Operacionais_Despesas_com_Ocupacao",
        "DRE_Desp_Operacionais_Despesas_com_depreciacao",
        "DRE_Desp_Operacionais_Despesas_tributarias",
        "DRE_Desp_Operacionais_Tot_Desp_Operacionais",
        "DRE_LO_antes_res_financeiro",
        "DRE_Receita_financeira",
        "DRE_Despesa_financeira",
        "DRE_Desp_Operacionais_Outras_receitas_operacionais",
        "DRE_Desp_Operacionais_Outras_despesas_operacionais",
        "DRE_LO_antes_do_IR_e_CSLL",
        "DRE_Imposto_de_Renda",
        "DRE_Contribuicao_Social",
        "DRE_Lucro_ou_Prejuizo_liquido"
    ]
    
    # Print a table header
    header = f"{'Métrica':<65} | " + " | ".join([f"{m}" for m in months]) + " | Total"
    print(header)
    print("-" * len(header))
    
    for key in keys:
        row_str = f"{key:<65} | "
        total = 0.0
        for m in months:
            val = results.get(m, {}).get(key, 0.0)
            row_str += f"{val:10,.2f} | "
            total += val
        row_str += f"{total:12,.2f}"
        print(row_str)

if __name__ == "__main__":
    main()
