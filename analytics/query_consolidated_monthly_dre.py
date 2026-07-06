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
    SELECT 
      data,
      descricao,
      SUM(vlr) as total_vlr
    FROM `bi-performance.BI_QA.VIZ_BALANCETE_AUTO_BI_NEW`
    WHERE cnpj IN ({cnpjs_str}) AND data IN ('2026-01', '2026-02', '2026-03')
    GROUP BY data, descricao
    ORDER BY data, descricao
    """
    
    results = {}
    for row in client.query(query).result():
        month = row.data
        desc = row.descricao
        vlr = row.total_vlr
        if month not in results:
            results[month] = {}
        results[month][desc] = vlr
        
    months = sorted(list(results.keys()))
    print("Consolidated Months:", months)
    
    keys = [
        "receita bruta",
        "Deduções da Receita Bruta",
        "DRE_Imp_Incidentes_Sobre_Receita",
        "dre_Receita_liquida",
        "Custo dos Produtos Vendidos",
        "DRE_Lucro_bruto",
        "DRE_Desp_Gastos_Gerais",
        "DRE_Desp_Operacionais_Despesas_comerciais",
        "DRE_Desp_Operacionais_Despesas_com_pessoal_Salarios_ordenados",
        "DRE_Desp_Operacionais_Despesas_com_pessoal_Beneficios",
        "DRE_Desp_Operacionais_Despesas_com_pessoal_Impostos",
        "DRE_Desp_Operacionais_Despesas_com_pessoal_Provisoes",
        "DRE_Desp_Operacionais_Despesas_administrativas",
        "DRE_Desp_Operacionais_Despesas_com_Ocupacao",
        "DRE_Desp_Operacionais_Despesas_com_depreciacao",
        "DRE_Desp_Operacionais_Despesas_tributarias",
        "DRE_Desp_Operacionais_Tot_Desp_Operacionais",
        "DRE_LO_antes_res_financeiro",
        "DRE_Receita_financeira",
        "DRE_Despesa_financeira",
        "DRE_Desp_Operacionais_Outras_receitas_operacionais",
        "DRE_Desp_Operacionais_Outras_despesas_operacionais",
        "DRE_LO_antes_do_IR_e_CSLL",
        "DRE_Imposto_de_Renda",
        "DRE_Contribuicao_Social",
        "DRE_Lucro_ou_Prejuizo_liquido"
    ]
    
    header = f"{'Métrica':<65} | " + " | ".join([f"{m}" for m in months]) + " | Total"
    print(header)
    print("-" * len(header))
    
    for key in keys:
        row_str = f"{key:<65} | "
        total = 0.0
        for m in months:
            val = results.get(m, {}).get(key, 0.0)
            row_str += f"{val:10,.2f} | "
            total += val
        row_str += f"{total:12,.2f}"
        print(row_str)

if __name__ == "__main__":
    main()
