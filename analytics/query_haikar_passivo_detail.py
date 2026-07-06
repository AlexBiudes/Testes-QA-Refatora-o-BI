import os
from google.cloud import bigquery

def main():
    if not os.environ.get("GOOGLE_APPLICATION_CREDENTIALS"):
        os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "c:\\Users\\alex.biudes\\Desktop\\Documentação\\MCP\\3telas\\gcp_key.json"
        
    client = bigquery.Client()
    
    # Query to check all unique values of (descricao, conta, grupo) where data = '2026-01' and company is in Grupo Haikar
    query = """
    SELECT DISTINCT descricao, conta, grupo
    FROM `bi-performance.BI_QA.VIZ_BALANCETE_AUTO_BI_NEW`
    WHERE grupo = 'Grupo Haikar' AND data = '2026-01'
    ORDER BY descricao
    """
    print("=== Distinct descricoes for Haikar in Jan 2026 ===")
    for row in client.query(query).result():
        print(f"Desc: {row.descricao:<50} | Conta: {row.conta}")

if __name__ == "__main__":
    main()
