# Roteiro de Validação de QA — Indicadores de Rentabilidade Simulado ACU

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — Indicadores de Rentabilidade Simulado ACU

### 📋 A. Objetivo da Tela
A página `Indicadores de Rentabilidade Simulado ACU` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
Ela responde a perguntas-chave de negócio, fornecendo visão gerencial e operacional sobre os dados.

### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)
- [ ] Módulo/Gráfico: **Período Atual** (card)
- [ ] Módulo/Gráfico: **Período Anterior** (card)
- [ ] Módulo/Gráfico: **Botão_voltar** (actionButton)

### 🔍 C. Segmentadores e Filtros Específicos
- [ ] Filtro: **Segmentador de Múltiplos** (Campo: `Múltiplos`)

### 📈 D. Regras de Negócio e Métricas Críticas
- [ ] Métrica: **rresultado_operacional** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_operacional$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MMargem_bruta_actual_month** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_op** — *lucro_operacional_simulado, receita_bruta_simulado*
- [ ] Métrica: **var_lucro_bruto%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_despesas_gerais_ACU$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_operacional_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_operacional%_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **ebitda_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_resultado_operacional_ACU_simulado_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **despesas_gerais_acu_ano_civil** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_liq_simulado$_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_receita_bruta_ACU_simulado_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MReceita_Bruta_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_bruto** — *lucro_bruto_simulado, receita_bruta_simulado*
- [ ] Métrica: **diferenca_var_receita_bruta%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%gastos_gerais** — *gastos_gerais$, MReceita_bruta*
- [ ] Métrica: **LLucro_liquido** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_despesas_gerais%** — *desp_gerais*
- [ ] Métrica: **var_receita_bruta$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_atual_mes_ano** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **GIRODOESTOQUELM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%LLucro_liquido_acu** — *LLucro_liquido_ACU, MReceita_Bruta_ACU*
- [ ] Métrica: **%margem_bruta** — *MMargem_Bruta_ACU, MReceita_Bruta_ACU*
- [ ] Métrica: **despesas_gerais_acu** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **ebitda_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_liq_simulado%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_op** — *lucro_operacional_simulado_ACU, receita_bruta_simulado_acu*
- [ ] Métrica: **vendas_menos_deducoes_aging** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%margem_bruta** — *MMargem_bruta_actual_month, MReceita_bruta*
- [ ] Métrica: **clientes_aging** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_operacional_ACU$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_desp_gerais_sinal** — *receita_bruta*
- [ ] Métrica: **var_despesas_gerais%_simulado_ACU** — *receita_bruta_ACU, desp_gerais*
- [ ] Métrica: **var_lucro_bruto$_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **desp_gerais** — *despesas_gerais_acu, MReceita_Bruta_ACU*
- [ ] Métrica: **simulador_quantidade** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **diferenca_%LLucro_liquido_acu** — *%LLucro_liquido_acu*
- [ ] Métrica: **var_lucro_bruto%_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_receita_bruta%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **prazo_medio_contas_receber_aging** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Compras no ano_aging** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **prazo_medio_giro_estoque_aging** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_ebitda$_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **dif_var_margem_brutaACU_simulado_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_operacional%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **EEbitda_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **rresultado_operacional_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MMargem_Bruta_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%lucro_liq** — *LLucro_liquido, MReceita_bruta*
- [ ] Métrica: **%Resultado_Op** — *rresultado_operacional, MReceita_bruta*
- [ ] Métrica: **var_lucro_operacional_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **EEBITDA_actual_month** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_liquido_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_lucro_liq_ACU_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Ano_Mes_Anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **despesas_gerais_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_liq** — *lucro_liquido_simulado, receita_bruta_simulado*
- [ ] Métrica: **lucro_bruto_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **receita_bruta_simulado_acu** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_receita_bruta** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_ebitda_simulado$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_gastos_gerais_ACU__simulado_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **ATCIR_Estoques_aging** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_receita_bruta%_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **fornecedores_aging** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **CCusto_grafico** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **prazo_medio_giro_estoque_aging_LM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_bruto$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **prazo_medio_contas_pagar_misto_aging_balancete_LM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_despesas_gerais$_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_despesas_gerais$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **LLucro_liquido_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **empresa_selecionada_ou_grupo** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **gastos_gerais$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_liquido_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_bruto_ACU$_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_bruto_ACU$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_ebitda$_ACU_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **desp_gerais** — *despesas_gerais_simulado_ACU, receita_bruta_simulado_acu*
- [ ] Métrica: **variacao_%gastos_gerais_ACU_simulado_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_operacional_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **diferenca_var_receita_bruta_ACU%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **contas receber** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **prazo_medio_pgto_misto_aging_balancete** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **VendasANOMenosDevACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **prazo_medio_contas_receber_misto_LM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Fornecedores liquidos** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **despesas_gerais_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_bruto_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_liq%_ACU_simulado_sinal** — *receita_bruta_acu_simulado, diferenca_%LLucro_liquido_acu*
- [ ] Métrica: **var_lucro_bruto_ACU%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%Resultado_Op_ACU** — *rresultado_operacional_ACU, MReceita_Bruta_ACU*
- [ ] Métrica: **prazo_medio_contas_pagar_aging** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **analise_espec_geral** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_%resultado_op** — *var_lucro_operacional_ACU%, var_lucro_operacional_ACU%*
- [ ] Métrica: **lucro_bruto** — *lucro_bruto_simulado_ACU, receita_bruta_simulado_acu*
- [ ] Métrica: **var_receita_bruta$_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **desp_gerais** — *despesas_gerais_simulado, receita_bruta_simulado*
- [ ] Métrica: **MReceita_bruta** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **prazo_medio_contas_receber_misto_aging_balancete** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_operacional_ACU%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_ebitda$_ACU_simulado_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_receita_bruta_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_liq_ACU_simulado$_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **CCusto_ACU_Aging_grafico** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **receita_bruta_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%Lucro_liquido_acu_LY** — *lucro_liquido_simulado_ACU, receita_bruta_simulado_acu*
- [ ] Métrica: **periodo_atual** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_liq_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **ATCIR_Estoques** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_receita_bruta_ACU$** — *Validar cálculo e exibição do valor.*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `simulador_quantidade` ➔ ``bi-performance.BI_PROD.SIMULADOR_QUANTIDADE``
- [ ] Tabela: `F_analise_especialistas` ➔ ``bi-performance.BI_PROD.F_ANALISE_ESPECIALISTAS``
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `Simulador PMP` ➔ ``bi-performance.BI_PROD.SIMULADOR PMP``
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `d_grupo_contas_analise_espec` ➔ ``bi-performance.BI_PROD.D_GRUPO_CONTAS_ANALISE_ESPEC``
- [ ] Tabela: `Simulador_PMR` ➔ ``bi-performance.BI_PROD.SIMULADOR_PMR``
- [ ] Tabela: `simulador_despesas_gerais` ➔ ``bi-performance.BI_PROD.SIMULADOR_DESPESAS_GERAIS``
- [ ] Tabela: `medidas_simulador` ➔ ``bi-performance.BI_PROD.MEDIDAS_SIMULADOR``
- [ ] Tabela: `simulador_preco` ➔ ``bi-performance.BI_PROD.SIMULADOR_PRECO``
- [ ] Tabela: `simulador_custos` ➔ ``bi-performance.BI_PROD.SIMULADOR_CUSTOS``
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `d_origem_operacao_geral` ➔ ``bi-performance.BI_PROD.D_ORIGEM_OPERACAO_GERAL``
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `Simulador_PME` ➔ ``bi-performance.BI_PROD.SIMULADOR_PME``
- [ ] Tabela: `medidas_aginglist` ➔ ``bi-performance.BI_PROD.MEDIDAS_AGINGLIST``