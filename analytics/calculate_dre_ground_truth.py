import os
from google.cloud import bigquery

def main():
    if not os.environ.get("GOOGLE_APPLICATION_CREDENTIALS"):
        os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "c:\\Users\\alex.biudes\\Desktop\\Documentação\\MCP\\3telas\\gcp_key.json"
        
    client = bigquery.Client()
    cnpj = "02702496000170" # Grafigel
    
    query_metrics = f"""
    WITH base AS (
      SELECT data, LOWER(descricao) as desc_lower, SUM(vlr) as total_vlr
      FROM `bi-performance.BI_PROD.balancete_auto`
      WHERE cnpj = '{cnpj}' AND data IN ('12-2023', '12-2022')
      GROUP BY data, descricao
    )
    SELECT 
      data,
      -- MReceita_Liquida
      SUM(CASE WHEN desc_lower IN ('receita bruta', 'deduções da receita bruta', 'dre_imp_incidentes_sobre_receita') THEN total_vlr ELSE 0 END) as MReceita_Liquida,
      
      -- CCusto_grafico (multiplied by -1)
      SUM(CASE WHEN desc_lower = 'custo dos produtos vendidos' THEN total_vlr ELSE 0 END) * -1 as CCusto_grafico,
      
      -- despesaope (multiplied by -1)
      SUM(CASE WHEN desc_lower IN (
        'dre_desp_operacionais_despesas_comerciais',
        'dre_desp_operacionais_despesas_com_pessoal_salarios_ordenados',
        'dre_desp_operacionais_despesas_com_pessoal_beneficios',
        'dre_desp_operacionais_despesas_com_pessoal_impostos',
        'dre_desp_operacionais_despesas_com_pessoal_provisoes',
        'dre_desp_operacionais_despesas_administrativas',
        'dre_desp_operacionais_despesas_com_ocupacao',
        'dre_desp_operacionais_despesas_com_depreciacao',
        'dre_desp_operacionais_despesas_tributarias',
        'dre_desp_operacionais_outras_despesas_operacionais',
        'dre_desp_operacionais_outras_receitas_operacionais'
      ) THEN total_vlr ELSE 0 END) * -1 as despesaope,
      
      -- rresultado_operacional
      SUM(CASE WHEN desc_lower = 'dre_lo_antes_res_financeiro' THEN total_vlr ELSE 0 END) as rresultado_operacional,
      
      -- saldo_balancete (sum of all vlr)
      SUM(total_vlr) as saldo_balancete
    FROM base
    GROUP BY data
    """
    
    print("=== Correct DRE Metrics for Grafigel ===")
    for row in client.query(query_metrics).result():
        print(f"Period: {row.data}")
        print(f"  MReceita_Liquida:         {row.MReceita_Liquida:,.2f}")
        print(f"  CCusto_grafico:           {row.CCusto_grafico:,.2f}")
        print(f"  despesaope:               {row.despesaope:,.2f}")
        print(f"  rresultado_operacional:   {row.rresultado_operacional:,.2f}")
        print(f"  saldo_balancete:          {row.saldo_balancete:,.2f}")
        print("-" * 40)

if __name__ == "__main__":
    main()
