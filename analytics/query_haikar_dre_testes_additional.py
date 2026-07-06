import os
from google.cloud import bigquery

def main():
    if not os.environ.get("GOOGLE_APPLICATION_CREDENTIALS"):
        os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "c:\\Users\\alex.biudes\\Desktop\\Documentação\\MCP\\3telas\\gcp_key.json"
        
    client = bigquery.Client()
    cnpj = "00066871000108" # HAIKAR VEICULOS LTDA
    
    query = f"""
    SELECT 
      data,
      descricao,
      SUM(vlr) as total_vlr
    FROM `bi-performance.BI_QA.VIZ_BALANCETE_AUTO_BI_NEW`
    WHERE cnpj = '{cnpj}' 
      AND (
        data IN ('2026-01', '2026-02', '2026-03', '2026-04', '2026-05', '2026-06')
        OR data IN ('2025-01', '2025-02', '2025-03', '2025-04', '2025-05', '2025-06')
      )
    GROUP BY data, descricao
    """
    
    results = {}
    for row in client.query(query).result():
        month = row.data
        desc = row.descricao
        vlr = row.total_vlr
        if month not in results:
            results[month] = {}
        results[month][desc] = vlr
        
    months_short = ['01', '02', '03', '04', '05', '06']
    
    print("=== TESTES_DRE: COMPLETE METRIC MATRIX (2026 vs 2025) ===")
    
    # 1. EBITDA vs EBITDA ACU
    print("\n1. EBITDA & EBITDA ACU")
    print(f"{'Mês':<5} | {'EBITDA 26':<12} | {'EBITDA ACU 26':<14} | {'EBITDA 25':<12} | {'EBITDA ACU 25':<14}")
    print("-" * 68)
    eb_acu_26, eb_acu_25 = 0.0, 0.0
    for m in months_short:
        eb26 = results.get(f"2026-{m}", {}).get("DRE_ebitda", 0.0)
        eb25 = results.get(f"2025-{m}", {}).get("DRE_ebitda", 0.0)
        eb_acu_26 += eb26
        eb_acu_25 += eb25
        print(f"{m:<5} | {eb26:12,.2f} | {eb_acu_26:14,.2f} | {eb25:12,.2f} | {eb_acu_25:14,.2f}")
        
    # 2. Resultado Operacional vs Resultado Operacional ACU
    print("\n2. Resultado Operacional & Resultado Operacional ACU")
    print(f"{'Mês':<5} | {'ResOpe 26':<12} | {'ResOpe ACU 26':<14} | {'ResOpe 25':<12} | {'ResOpe ACU 25':<14}")
    print("-" * 68)
    ro_acu_26, ro_acu_25 = 0.0, 0.0
    for m in months_short:
        ro26 = results.get(f"2026-{m}", {}).get("DRE_LO_antes_res_financeiro", 0.0)
        ro25 = results.get(f"2025-{m}", {}).get("DRE_LO_antes_res_financeiro", 0.0)
        ro_acu_26 += ro26
        ro_acu_25 += ro25
        print(f"{m:<5} | {ro26:12,.2f} | {ro_acu_26:14,.2f} | {ro25:12,.2f} | {ro_acu_25:14,.2f}")
        
    # 3. Depreciação vs Depreciação ACU
    print("\n3. Depreciação & Depreciação ACU")
    print(f"{'Mês':<5} | {'Deprec 26':<12} | {'Deprec ACU 26':<14} | {'Deprec 25':<12} | {'Deprec ACU 25':<14}")
    print("-" * 68)
    dep_acu_26, dep_acu_25 = 0.0, 0.0
    for m in months_short:
        # Note: Depreciação is typically negative in the database, we multiply by -1 to show positive values if desired or show actual database values. Let's keep actual database values.
        dep26 = results.get(f"2026-{m}", {}).get("DRE_Desp_Operacionais_Despesas_com_depreciacao", 0.0)
        dep25 = results.get(f"2025-{m}", {}).get("DRE_Desp_Operacionais_Despesas_com_depreciacao", 0.0)
        dep_acu_26 += dep26
        dep_acu_25 += dep25
        print(f"{m:<5} | {dep26:12,.2f} | {dep_acu_26:14,.2f} | {dep25:12,.2f} | {dep_acu_25:14,.2f}")
        
    # 4. desp_operac_ebit (Operational expenses excluding depreciation)
    print("\n4. desp_operac_ebit (Desp. Operacionais exc. Depreciação)")
    print(f"{'Mês':<5} | {'desp_ope_ebit 26':<18} | {'desp_ope_ebit 25':<18}")
    print("-" * 50)
    for m in months_short:
        tot_ope_26 = results.get(f"2026-{m}", {}).get("DRE_Desp_Operacionais_Tot_Desp_Operacionais", 0.0)
        dep26 = results.get(f"2026-{m}", {}).get("DRE_Desp_Operacionais_Despesas_com_depreciacao", 0.0)
        ebit_ope_26 = (tot_ope_26 - dep26) * -1
        
        tot_ope_25 = results.get(f"2025-{m}", {}).get("DRE_Desp_Operacionais_Tot_Desp_Operacionais", 0.0)
        dep25 = results.get(f"2025-{m}", {}).get("DRE_Desp_Operacionais_Despesas_com_depreciacao", 0.0)
        ebit_ope_25 = (tot_ope_25 - dep25) * -1
        
        print(f"{m:<5} | {ebit_ope_26:18,.2f} | {ebit_ope_25:18,.2f}")

if __name__ == "__main__":
    main()
