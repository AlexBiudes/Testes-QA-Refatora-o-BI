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
    # Also we want monthly sum(vlr) which is saldo_balancete_AM
    monthly_sums = {}
    
    for row in client.query(query).result():
        month = row.data
        desc = row.descricao
        vlr = row.total_vlr
        if month not in results:
            results[month] = {}
            monthly_sums[month] = 0.0
        results[month][desc] = vlr
        monthly_sums[month] += vlr
        
    months_short = ['01', '02', '03', '04', '05', '06']
    
    print("=== DRE BenchMk & DRE_expand_Benchmk METRICS FOR HAIKAR MATRIZ (2026 vs 2025) ===")
    
    metrics = [
        ("MReceita_Liquida", "dre_Receita_liquida", 1.0),
        ("CCusto_grafico", "Custo dos Produtos Vendidos", -1.0),
        ("despesaope", "DRE_Desp_Operacionais_Tot_Desp_Operacionais", -1.0),
        ("rresultado_operacional", "DRE_LO_antes_res_financeiro", 1.0)
    ]
    
    for label, bq_desc, mult in metrics:
        print(f"\nMetric: {label} (Desc: {bq_desc})")
        print(f"{'Mês':<5} | {'Valor 2026':<15} | {'Valor 2025 (LY)':<15}")
        print("-" * 45)
        for m in months_short:
            m2026 = f"2026-{m}"
            m2025 = f"2025-{m}"
            
            val2026 = results.get(m2026, {}).get(bq_desc, 0.0) * mult
            val2025 = results.get(m2025, {}).get(bq_desc, 0.0) * mult
            
            print(f"{m:<5} | {val2026:15,.2f} | {val2025:15,.2f}")
            
    print("\n=== saldo_balancete_AM (Soma total dos valores da conta no mês) ===")
    print(f"{'Mês':<5} | {'Saldo 2026':<15} | {'Saldo 2025 (LY)':<15}")
    print("-" * 45)
    for m in months_short:
        m2026 = f"2026-{m}"
        m2025 = f"2025-{m}"
        
        sum2026 = monthly_sums.get(m2026, 0.0)
        sum2025 = monthly_sums.get(m2025, 0.0)
        print(f"{m:<5} | {sum2026:15,.2f} | {sum2025:15,.2f}")

if __name__ == "__main__":
    main()
