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
    
    query = f"""
    SELECT DISTINCT data, descricao, SUM(vlr) as total_vlr
    FROM `bi-performance.BI_QA.VIZ_BALANCETE_AUTO_BI_NEW`
    WHERE cnpj IN ({cnpjs_str}) AND data IN ('2026-01', '2026-02') AND (descricao LIKE 'BL_PASSCIR_%' OR descricao = 'BL_PASSCIR_soma')
    GROUP BY data, descricao
    ORDER BY data, descricao
    """
    
    print("=== All categories matching BL_PASSCIR_ ===")
    for row in client.query(query).result():
         print(f"Date: {row.data} | Desc: {row.descricao:<45} | Sum: {row.total_vlr:,.2f}")

if __name__ == "__main__":
    main()
