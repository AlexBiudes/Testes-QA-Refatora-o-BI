import os
from google.cloud import bigquery

def main():
    if not os.environ.get("GOOGLE_APPLICATION_CREDENTIALS"):
        os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "c:\\Users\\alex.biudes\\Desktop\\Documentação\\MCP\\3telas\\gcp_key.json"
        
    client = bigquery.Client()
    
    haikar_cnpjs = [
        '36774442000132', '02141477115', '00066871000299', '36774442000302',
        '01208816000178', '43204337000123', '08714253000139', '09534517000135',
        '36774442000485', '36774442000213', '10686203000137', '00066871000108',
        '00066871000370', '02247567000192', '41156954000175', '10871095000172'
    ]
    
    cnpjs_str = ", ".join([f"'{c}'" for c in haikar_cnpjs])
    
    # Let's search for rows with absolute value around 6,068,347.72 or see if there is any other BL_ category we missed
    query = f"""
    SELECT data, descricao, SUM(vlr) as total_vlr
    FROM `bi-performance.BI_QA.VIZ_BALANCETE_AUTO_BI_NEW`
    WHERE cnpj IN ({cnpjs_str}) AND data = '2026-01'
    GROUP BY data, descricao
    HAVING abs(total_vlr) > 100000
    ORDER BY total_vlr
    """
    
    print("=== All categories for Haikar with |vlr| > 100k in Jan 2026 ===")
    for row in client.query(query).result():
         print(f"Desc: {row.descricao:<50} | Sum: {row.total_vlr:,.2f}")

if __name__ == "__main__":
    main()
