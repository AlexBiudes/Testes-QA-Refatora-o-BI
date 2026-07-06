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
    SELECT data, descricao, SUM(vlr) as total_vlr
    FROM `bi-performance.BI_QA.VIZ_BALANCETE_AUTO_BI_NEW`
    WHERE cnpj IN ({cnpjs_str}) AND data = '2026-01' AND (descricao LIKE 'BL_PASSCIR_%' OR descricao = 'BL_PASSCIR_soma')
    GROUP BY data, descricao
    ORDER BY total_vlr
    """
    
    print("=== All BL_PASSCIR_* categories for Jan 2026 ===")
    total_components = 0.0
    for row in client.query(query).result():
         if row.descricao == 'BL_PASSCIR_soma':
             print(f"TOTAL SOMA: {row.descricao:<45} | Sum: {row.total_vlr:,.2f}")
         else:
             print(f"Component : {row.descricao:<45} | Sum: {row.total_vlr:,.2f}")
             total_components += row.total_vlr
             
    print(f"\nSum of components: {total_components:,.2f}")

if __name__ == "__main__":
    main()
