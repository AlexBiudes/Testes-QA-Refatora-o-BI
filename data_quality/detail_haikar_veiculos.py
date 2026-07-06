import os
from google.cloud import bigquery

def main():
    if not os.environ.get("GOOGLE_APPLICATION_CREDENTIALS"):
        os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "c:\\Users\\alex.biudes\\Desktop\\Documentação\\MCP\\3telas\\gcp_key.json"
        
    client = bigquery.Client()
    
    query = """
    SELECT descricao, conta, SUM(vlr) as total_vlr
    FROM `bi-performance.BI_QA.VIZ_BALANCETE_AUTO_BI_NEW`
    WHERE cnpj = '00066871000108' AND data = '2026-01' AND (descricao LIKE 'BL_PASSCIR_%' OR descricao = 'BL_PASSCIR_soma')
    GROUP BY descricao, conta
    ORDER BY descricao, conta
    """
    
    print("=== Breakdown of BL_PASSCIR_* for HAIKAR VEICULOS LTDA in Jan 2026 ===")
    for row in client.query(query).result():
         print(f"Desc: {row.descricao:<40} | Conta: {row.conta:<15} | Sum: {row.total_vlr:,.2f}")

if __name__ == "__main__":
    main()
