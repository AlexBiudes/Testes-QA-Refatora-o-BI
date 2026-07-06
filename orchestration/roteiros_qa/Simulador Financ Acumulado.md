# Roteiro de Validação de QA — Simulador Financ Acumulado

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — Simulador Financ Acumulado

### 📋 A. Objetivo da Tela
A página `Simulador Financ Acumulado` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
Ela responde a perguntas-chave de negócio, fornecendo visão gerencial e operacional sobre os dados.

### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)
- [ ] Módulo/Gráfico: **cx liq invest** (textbox)
- [ ] Módulo/Gráfico: **Evolução da Receita Líquida X Custos** (clusteredColumnChart)
- [ ] Módulo/Gráfico: **Evolução da Receita Líquida Ano Atual X Ano Anterior** (clusteredColumnChart)
- [ ] Módulo/Gráfico: **Evolução da Receita Líquida X Despesas Operacionais** (clusteredColumnChart)
- [ ] Módulo/Gráfico: **Evolução dos Custos Ano Atual X Ano Anterior** (clusteredColumnChart)
- [ ] Módulo/Gráfico: **Evolução da Receita Líquida X Resultado Operacional** (clusteredColumnChart)
- [ ] Módulo/Gráfico: **Evolução do Resultado Operacional Ano Atual X Ano Anterior** (clusteredColumnChart)
- [ ] Módulo/Gráfico: **Filtro Origem Operação** (slicer)

### 🔍 C. Segmentadores e Filtros Específicos
- [ ] Filtro: **Segmentador de Múltiplos** (Campo: `Múltiplos`)

### 📈 D. Regras de Negócio e Métricas Críticas
- [ ] Métrica: **lucro_operacional_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_operacional$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **dfc_var_estoque_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_despesas_gerais$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **dfc_contas_pagar_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_liquido_simulado_card** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_bruto%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **deducoes_impostos** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **dfc_var_caixa_liq** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MReceita_Liquida_LY** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_caixa_iq_card** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **dfc_var_caixa_liq_financ** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao%_caixa_liq_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_contas_pagar_simulado_total** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_despesas_gerais%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **dfc_var_caixa_liq_financ_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_caixa_liq_operac_video_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_custo%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **LLucro_liquido_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **dfc_var_fluxo_financiamentos_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_operacional%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **dfc_var_caixa_liq_caixa_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **dfc_contas_receber_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **CCusto_actual_month_positivo** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **dfc_resultado_ajustado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_caixa_liq_invest_video_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **simulador_reduc_dias_CR** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **dfc_var_fluxo_investimentos_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_contas_receber_simulado_total_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **dfc_estoque_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MReceita_Liquida_actual_month** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **dfc_var_caixa_liq_invest_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_receita_bruta%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **dfc_var_caixa_liq_ope_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MReceita_bruta** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_deducoes_impostos%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_PMGE_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **dfc_var_caixa_liq_ope_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **custo_simulado** — *Receitabruta, CCusto_actual_month, Valor simulador_custos*
- [ ] Métrica: **dfc_resultado_ajustado_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **valor_dias_PMR_simulador** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **deducoes_impostos_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_PMR_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **rresultado_operacionalLY** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_bruto_actual_month** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **despesas_gerais_actual_month_positivo** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_bruto_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Valor simulador_despesas_gerais** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **dfc_var_contas_pagar_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_caixa_liq_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **prazo_medio_contas_pagar_simulado_TOTAL** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_qtd_simulado_dfc** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MReceita_Liquida** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_estoque_PMP** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_receita_bruta$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **dfc_var_caixa_liq_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_custo$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **dif_dfc_var_caixa_liq** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Valor simulador_custos** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **CCustoLY_grafico** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_caixa_liq_video_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_receita_liq%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **receita_bruta_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_bruto$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_estoques_video_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_estoques_total_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **receita_liquida_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_caixa_liq_ope_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_PMP_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_contas_receber_video_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **valor_dias_PMP_simulador** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **CCusto_grafico** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_liq_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **despesas_gerais_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **simulador_switch_DRE** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **dfc_var_contas_receber_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_contas_pagar_video_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **prazo_medio_giro_do_estoque_simulado_TOTAL** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_clientes_simulado_din** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_liquido_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **dfc_var_caixa_liq_invest_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_caixa_liq_invest_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **simulador_var_contas_pagar_dias_** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **simulador_quantidade** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **valor_dias_PME_simulador** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **rresultado_operacional** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Prazo_medio_contas_receber_simulado_TOTAL** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **despesaope** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Valor Var Qtd** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_contas_receber_simulado_DRE** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **dfc_variacao_operacional_outras_contas_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_contas_pagar_simulado_total_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_lucro_liquido_video_simulado_ACU** — *Validar cálculo e exibição do valor.*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `d_mascara_DRE` ➔ ``bi-performance.BI_PROD.D_MASCARA_DRE``
- [ ] Tabela: `simulador_custos` ➔ ``bi-performance.BI_PROD.SIMULADOR_CUSTOS``
- [ ] Tabela: `d_origem_operacao_geral` ➔ ``bi-performance.BI_PROD.D_ORIGEM_OPERACAO_GERAL``
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `simulador_despesas_gerais` ➔ ``bi-performance.BI_PROD.SIMULADOR_DESPESAS_GERAIS``
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `Simulador_PME` ➔ ``bi-performance.BI_PROD.SIMULADOR_PME``
- [ ] Tabela: `Simulador_PMR` ➔ ``bi-performance.BI_PROD.SIMULADOR_PMR``
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `simulador_preco` ➔ ``bi-performance.BI_PROD.SIMULADOR_PRECO``
- [ ] Tabela: `simulador_quantidade` ➔ ``bi-performance.BI_PROD.SIMULADOR_QUANTIDADE``
- [ ] Tabela: `Simulador PMP` ➔ ``bi-performance.BI_PROD.SIMULADOR PMP``
- [ ] Tabela: `medidas_simulador` ➔ ``bi-performance.BI_PROD.MEDIDAS_SIMULADOR``