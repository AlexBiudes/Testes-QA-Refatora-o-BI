import os
from google.cloud import bigquery

def main():
    if not os.environ.get("GOOGLE_APPLICATION_CREDENTIALS"):
        os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "c:\\Users\\alex.biudes\\Desktop\\Documentação\\MCP\\3telas\\gcp_key.json"
        
    client = bigquery.Client()
    
    query = """
    SELECT descricao, SUM(vlr) as total_vlr
    FROM `bi-performance.BI_QA.VIZ_BALANCETE_AUTO_BI_NEW`
    WHERE data IN ('2026-01', '2026-02', '2026-03')
      AND (descricao LIKE 'DRE_%')
    GROUP BY descricao
    ORDER BY total_vlr
    """
    
    print("=== Consolidated DRE accounts for Jan-Mar 2026 ===")
    for row in client.query(query).result():
        print(f"Desc: {row.descricao:<65} | Sum: {row.total_vlr:,.2f}")

if __name__ == "__main__":
    main()
