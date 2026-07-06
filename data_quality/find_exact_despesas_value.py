import os
from google.cloud import bigquery

def main():
    if not os.environ.get("GOOGLE_APPLICATION_CREDENTIALS"):
        os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "c:\\Users\\alex.biudes\\Desktop\\Documentação\\MCP\\3telas\\gcp_key.json"
        
    client = bigquery.Client()
    
    # Query to find any description with sum around 1,830,824.77 in Jan-Mar 2026
    query = """
    SELECT descricao, SUM(vlr) as total_vlr
    FROM `bi-performance.BI_QA.VIZ_BALANCETE_AUTO_BI_NEW`
    WHERE data IN ('2026-01', '2026-02', '2026-03')
    GROUP BY descricao
    HAVING ABS(SUM(vlr) - 1830824.77) < 10000 OR ABS(SUM(vlr) + 1830824.77) < 10000
    """
    
    print("=== Accounts matching ~1.83M ===")
    for row in client.query(query).result():
        print(f"Desc: {row.descricao:<60} | Sum: {row.total_vlr:,.2f}")

if __name__ == "__main__":
    main()
