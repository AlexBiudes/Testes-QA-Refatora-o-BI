import os
from google.cloud import bigquery

def main():
    if not os.environ.get("GOOGLE_APPLICATION_CREDENTIALS"):
        os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "c:\\Users\\alex.biudes\\Desktop\\Documentação\\MCP\\3telas\\gcp_key.json"
        
    client = bigquery.Client()
    cnpj = "00066871000108" # HAIKAR VEICULOS LTDA
    
    # Query current year (2026) and last year (2025) for months 01 to 06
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
        
    # We want to display the metrics side-by-side (2026 vs 2025)
    months_short = ['01', '02', '03', '04', '05', '06']
    
    print("=== DRE EXPAND METRICS FOR HAIKAR MATRIZ (2026 vs 2025) ===")
    
    metrics = [
        ("MReceita_Liquida", "dre_Receita_liquida", 1.0),
        ("CCusto_grafico", "Custo dos Produtos Vendidos", -1.0),
        ("despesaope", "DRE_Desp_Operacionais_Tot_Desp_Operacionais", -1.0),
        ("rresultado_operacional", "DRE_LO_antes_res_financeiro", 1.0)
    ]
    
    for label, bq_desc, mult in metrics:
        print(f"\nMetric: {label} (Desc: {bq_desc})")
        print(f"{'Mês':<5} | {'Valor 2026':<15} | {'Valor 2025 (LY)':<15} | {'Variação Abs':<15} | {'Variação %':<10}")
        print("-" * 70)
        
        y2026_total = 0.0
        y2025_total = 0.0
        
        for m in months_short:
            m2026 = f"2026-{m}"
            m2025 = f"2025-{m}"
            
            val2026 = results.get(m2026, {}).get(bq_desc, 0.0) * mult
            val2025 = results.get(m2025, {}).get(bq_desc, 0.0) * mult
            
            y2026_total += val2026
            y2025_total += val2025
            
            diff = val2026 - val2025
            pct = (diff / val2025 * 100.0) if val2025 != 0 else 0.0
            
            print(f"{m:<5} | {val2026:15,.2f} | {val2025:15,.2f} | {diff:15,.2f} | {pct:8.2f}%")
            
        diff_tot = y2026_total - y2025_total
        pct_tot = (diff_tot / y2025_total * 100.0) if y2025_total != 0 else 0.0
        print("-" * 70)
        print(f"{'Total':<5} | {y2026_total:15,.2f} | {y2025_total:15,.2f} | {diff_tot:15,.2f} | {pct_tot:8.2f}%")

if __name__ == "__main__":
    main()
