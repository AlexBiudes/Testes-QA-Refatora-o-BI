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
    WHERE cnpj = '{cnpj}' 
      AND (
        data IN ('2026-01', '2026-02', '2026-03', '2026-04', '2026-05', '2026-06')
        OR data IN ('2025-01', '2025-02', '2025-03', '2025-04', '2025-05', '2025-06')
      )
    GROUP BY data, descricao
    """
    
    results = {}
    for row in client.query(query).result():
        month = row.data
        desc = row.descricao
        vlr = row.total_vlr
        if month not in results:
            results[month] = {}
        results[month][desc] = vlr
        
    months = ['01', '02', '03', '04', '05']
    
    # 1. TESTES_DRE - EBITDA and Accumulated EBITDA
    print("=== TESTES_DRE: EBITDA AND ACCUMULATED METRICS (Haikar Matriz) ===")
    
    eb_acu_2026 = 0.0
    eb_acu_2025 = 0.0
    ro_acu_2026 = 0.0
    ro_acu_2025 = 0.0
    
    print(f"{'Mês':<5} | {'EBITDA 2026':<15} | {'EBITDA ACU 2026':<17} | {'EBITDA 2025':<15} | {'EBITDA ACU 2025 (LY)':<22}")
    print("-" * 85)
    
    for m in months:
        m2026 = f"2026-{m}"
        m2025 = f"2025-{m}"
        
        eb2026 = results.get(m2026, {}).get("DRE_ebitda", 0.0)
        eb2025 = results.get(m2025, {}).get("DRE_ebitda", 0.0)
        
        eb_acu_2026 += eb2026
        eb_acu_2025 += eb2025
        
        print(f"{m:<5} | {eb2026:15,.2f} | {eb_acu_2026:17,.2f} | {eb2025:15,.2f} | {eb_acu_2025:22,.2f}")
        
    # 2. DRE TRI - Quarterly Metrics
    print("\n=== DRE TRI: QUARTERLY AGGREGATIONS (Haikar Matriz 2026) ===")
    
    # Let's map Q1 = 01 + 02 + 03, Q2 = 04 + 05 (since 06 is missing)
    quarters = {
        "Q1 2026": ['2026-01', '2026-02', '2026-03'],
        "Q2 2026 (YTD)": ['2026-04', '2026-05']
    }
    
    q_metrics = [
        ("Receita Líquida", "dre_Receita_liquida", 1.0),
        ("(-) Custos", "Custo dos Produtos Vendidos", -1.0),
        ("Resultado Operacional", "DRE_LO_antes_res_financeiro", 1.0),
        ("Lucro Líquido", "DRE_Lucro_ou_Prejuizo_liquido", 1.0)
    ]
    
    for q_name, q_months in quarters.items():
        print(f"\nQuarter: {q_name}")
        print(f"{'Métrica':<30} | {'Soma do Trimestre':<20}")
        print("-" * 55)
        for label, bq_desc, mult in q_metrics:
            q_sum = 0.0
            for m in q_months:
                q_sum += results.get(m, {}).get(bq_desc, 0.0) * mult
            print(f"{label:<30} | {q_sum:20,.2f}")

if __name__ == "__main__":
    main()
