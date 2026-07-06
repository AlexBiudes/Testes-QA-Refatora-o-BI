import os
from google.cloud import bigquery

def main():
    if not os.environ.get("GOOGLE_APPLICATION_CREDENTIALS"):
        os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "c:\\Users\\alex.biudes\\Desktop\\Documentação\\MCP\\3telas\\gcp_key.json"
        
    client = bigquery.Client()
    cnpj = "00066871000108" # Haikar Matriz
    
    query = f"""
    SELECT descricao, SUM(vlr) as total_vlr
    FROM `bi-performance.BI_QA.VIZ_BALANCETE_AUTO_BI_NEW`
    WHERE cnpj = '{cnpj}' AND data IN ('2026-01', '2026-02', '2026-03', '2026-04', '2026-05', '2026-06')
      AND (descricao LIKE 'DRE_Desp_Operacionais_%' OR descricao = 'DRE_Desp_Operacionais_Tot_Desp_Operacionais')
    GROUP BY descricao
    ORDER BY total_vlr
    """
    
    print("=== Despesas Operacionais for Haikar Matriz (Jan-Jun 2026) ===")
    for row in client.query(query).result():
        print(f"Desc: {row.descricao:<65} | Sum: {row.total_vlr:,.2f}")

if __name__ == "__main__":
    main()
