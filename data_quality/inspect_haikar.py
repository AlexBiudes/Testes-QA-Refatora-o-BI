import os
from google.cloud import bigquery

def main():
    if not os.environ.get("GOOGLE_APPLICATION_CREDENTIALS"):
        os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "c:\\Users\\alex.biudes\\Desktop\\Documentação\\MCP\\3telas\\gcp_key.json"
        
    client = bigquery.Client()
    
    # 1. Find CNPJs for Grupo Haikar in BI_QA.VIZ_BALANCETE_AUTO_BI_NEW
    query = """
    SELECT DISTINCT cnpj, empresa, grupo 
    FROM `bi-performance.BI_QA.VIZ_BALANCETE_AUTO_BI_NEW` 
    WHERE grupo = 'Grupo Haikar' or empresa LIKE '%Haikar%'
    """
    print("=== CNPJs for Grupo Haikar in BI_QA ===")
    haikar_cnpjs = []
    for row in client.query(query).result():
        print(f"CNPJ: {row.cnpj} | Empresa: {row.empresa} | Grupo: {row.grupo}")
        haikar_cnpjs.append(row.cnpj)
        
    if not haikar_cnpjs:
        print("No Haikar CNPJs found in BI_QA!")
        return
        
    cnpjs_str = ", ".join([f"'{c}'" for c in haikar_cnpjs])
    
    # Let's check some sample rows to see date formats and values
    query_sample = f"""
    SELECT * 
    FROM `bi-performance.BI_QA.VIZ_BALANCETE_AUTO_BI_NEW`
    WHERE cnpj IN ({cnpjs_str})
    LIMIT 10
    """
    print("\n=== Sample records in BI_QA ===")
    for row in client.query(query_sample).result():
         print(dict(row.items()))
         
    # Query sums by descricao for 2026 dates
    query2 = f"""
    SELECT data, descricao, SUM(vlr) as total_vlr
    FROM `bi-performance.BI_QA.VIZ_BALANCETE_AUTO_BI_NEW`
    WHERE cnpj IN ({cnpjs_str}) AND data IN ('01-2026', '02-2026', '2026-01-01', '2026-02-01')
    GROUP BY data, descricao
    ORDER BY data, descricao
    """
    print("\n=== Sum of vlr by descricao for Grupo Haikar in BI_QA ===")
    for row in client.query(query2).result():
        print(f"Date: {row.data} | Descricao: {row.descricao:<45} | Sum(vlr): {row.total_vlr:,.2f}")

if __name__ == "__main__":
    main()
