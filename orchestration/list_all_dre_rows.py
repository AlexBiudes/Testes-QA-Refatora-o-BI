import os
from google.cloud import bigquery

def main():
    if not os.environ.get("GOOGLE_APPLICATION_CREDENTIALS"):
        os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "c:\\Users\\alex.biudes\\Desktop\\Documentação\\MCP\\3telas\\gcp_key.json"
        
    client = bigquery.Client()
    cnpj = "02702496000170" # Grafigel
    
    query = f"""
    SELECT descricao, SUM(vlr) as total_vlr
    FROM `bi-performance.BI_PROD.balancete_auto`
    WHERE cnpj = '{cnpj}' AND data = '12-2023'
    GROUP BY descricao
    ORDER BY total_vlr
    """
    
    print("=== All accounts for Grafigel (12-2023) ===")
    for row in client.query(query).result():
         if row.descricao.startswith("DRE_") or row.descricao.lower() in ["receita bruta", "deduções da receita bruta", "custo dos produtos vendidos", "dre_receita_liquida"]:
             print(f"Desc: {row.descricao:<55} | Sum: {row.total_vlr:,.2f}")

if __name__ == "__main__":
    main()
