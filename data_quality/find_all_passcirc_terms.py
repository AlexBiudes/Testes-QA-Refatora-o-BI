import os
from google.cloud import bigquery

def main():
    if not os.environ.get("GOOGLE_APPLICATION_CREDENTIALS"):
        os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "c:\\Users\\alex.biudes\\Desktop\\Documentação\\MCP\\3telas\\gcp_key.json"
        
    client = bigquery.Client()
    
    query = """
    SELECT DISTINCT descricao 
    FROM `bi-performance.BI_QA.VIZ_BALANCETE_AUTO_BI_NEW`
    WHERE descricao LIKE 'BL_PASS%'
    ORDER BY descricao
    """
    for row in client.query(query).result():
        print(f" - {row.descricao}")

if __name__ == "__main__":
    main()
