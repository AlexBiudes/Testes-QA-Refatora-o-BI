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
    SELECT cnpj, empresa, descricao, SUM(vlr) as total_vlr
    FROM `bi-performance.BI_QA.VIZ_BALANCETE_AUTO_BI_NEW`
    WHERE cnpj IN ({cnpjs_str}) AND data = '2026-01' AND (descricao LIKE 'BL_PASSCIR_%' OR descricao = 'BL_PASSCIR_soma')
    GROUP BY cnpj, empresa, descricao
    """
    
    results = list(client.query(query).result())
    
    companies = {}
    for row in results:
        cnpj = row.cnpj
        if cnpj not in companies:
            companies[cnpj] = {"name": row.empresa, "soma": 0.0, "components_abs_sum": 0.0, "details": []}
        
        if row.descricao == 'BL_PASSCIR_soma':
            companies[cnpj]["soma"] = row.total_vlr
        else:
            companies[cnpj]["components_abs_sum"] += abs(row.total_vlr)
            companies[cnpj]["details"].append((row.descricao, row.total_vlr))
            
    print(f"{'CNPJ':<15} | {'Empresa':<40} | {'|Soma (Col)|':<15} | {'Sum |Components|':<15} | {'Diff':<15}")
    print("-" * 110)
    for cnpj, data in companies.items():
        diff = abs(data["soma"]) - data["components_abs_sum"]
        print(f"{cnpj:<15} | {data['name'][:40]:<40} | {abs(data['soma']):,.2f} | {data['components_abs_sum']:,.2f} | {diff:,.2f}")
        
if __name__ == "__main__":
    main()
