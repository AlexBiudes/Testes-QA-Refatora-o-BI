import os
from google.cloud import bigquery

def main():
    if not os.environ.get("GOOGLE_APPLICATION_CREDENTIALS"):
        os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "c:\\Users\\alex.biudes\\Desktop\\Documentação\\MCP\\3telas\\gcp_key.json"
        
    client = bigquery.Client()
    cnpj = "00066871000108" # HAIKAR VEICULOS LTDA
    
    query = f"""
    WITH base AS (
      SELECT data, LOWER(descricao) as desc_lower, SUM(vlr) as total_vlr
      FROM `bi-performance.BI_QA.VIZ_BALANCETE_AUTO_BI_NEW`
      WHERE cnpj = '{cnpj}' AND data IN ('2026-01', '2026-02', '2026-03', '2026-04', '2026-05', '2026-06')
      GROUP BY data, descricao
    )
    SELECT 
      -- Receita Bruta
      SUM(CASE WHEN desc_lower = 'receita bruta' THEN total_vlr ELSE 0 END) as receita_bruta,
      
      -- Deduções da Receita Bruta
      SUM(CASE WHEN desc_lower = 'deduções da receita bruta' THEN total_vlr ELSE 0 END) as deducoes,
      
      -- DRE_Imp_Incidentes_Sobre_Receita
      SUM(CASE WHEN desc_lower = 'dre_imp_incidentes_sobre_receita' THEN total_vlr ELSE 0 END) as impostos_incidentes,
      
      -- CCusto_grafico
      SUM(CASE WHEN desc_lower = 'custo dos produtos vendidos' THEN total_vlr ELSE 0 END) * -1 as custos_produtos,
      
      -- Margem Bruta
      SUM(CASE WHEN desc_lower = 'dre_lucro_bruto' THEN total_vlr ELSE 0 END) as margem_bruta
    FROM base
    """
    
    print("=== DRE database validation for Haikar Matriz (Jan-Jun 2026) ===")
    for row in client.query(query).result():
        # Receita Liquida = receita_bruta + deducoes + impostos_incidentes
        rec_liq = row.receita_bruta + row.deducoes + row.impostos_incidentes
        print(f"Receita Bruta:          {row.receita_bruta:,.2f}")
        print(f"Deduções:               {row.deducoes:,.2f}")
        print(f"Impostos Incidentes:    {row.impostos_incidentes:,.2f}")
        print(f"Calculated Rec. Líq.:   {rec_liq:,.2f}")
        print(f"Custos Produtos:        {row.custos_produtos:,.2f}")
        print(f"Margem Bruta (DB):      {row.margem_bruta:,.2f}")
        print(f"Calculated Margem Br.:  {rec_liq - row.custos_produtos:,.2f}")

if __name__ == "__main__":
    main()
