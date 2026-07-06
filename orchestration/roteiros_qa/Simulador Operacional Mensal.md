# Roteiro de Validação de QA — Simulador Operacional Mensal

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — Simulador Operacional Mensal

### 📋 A. Objetivo da Tela
A página `Simulador Operacional Mensal` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
Ela responde a perguntas-chave de negócio, fornecendo visão gerencial e operacional sobre os dados.

### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)
- [ ] Módulo/Gráfico: **Filtro Origem Operação** (slicer)

### 🔍 C. Segmentadores e Filtros Específicos
- [ ] Filtro: **Segmentador de Múltiplos** (Campo: `Múltiplos`)

### 📈 D. Regras de Negócio e Métricas Críticas
- [ ] Métrica: **deducoes_impostos_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **simulador_desp_gerais** — *despesas_gerais_actual_month, MReceita_bruta*
- [ ] Métrica: **var_despesas_gerais$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Valor Var Qtd** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **deducoes_impostos** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_quantid_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_bruto$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_bruto** — *lucro_bruto_simulado, receita_bruta_simulado*
- [ ] Métrica: **MReceita_bruta** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **CCusto** — *CCusto_actual_month, MReceita_bruta*
- [ ] Métrica: **var_receita_liq$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **CCusto_actual_month_positivo** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_lucro_liquido_video_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_receita_bruta_video_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_lucro_operacional_video_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_bruto_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_receita_liq%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_liquido_simulado_card** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **simulador_switch_DRE** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **custo_simulado** — *Receitabruta, CCusto_actual_month, Valor simulador_custos*
- [ ] Métrica: **var_deducoes_impostos%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_liq_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_operacional_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **deduc_imp** — *deducoes_impostos_simulado, receita_bruta_simulado*
- [ ] Métrica: **receita_liq** — *receita_liquida_simulado, receita_bruta_simulado*
- [ ] Métrica: **custo_sim** — *custo_simulado, receita_bruta_simulado*
- [ ] Métrica: **lucro_liquido_card** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Valor simulador_despesas_gerais** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **despesas_gerais_simples** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_liquido_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **simulador_receita_liq** — *MReceita_Liquida_actual_month, MReceita_bruta*
- [ ] Métrica: **var_lucro_operacional$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_op** — *lucro_operacional_simulado, receita_bruta_simulado*
- [ ] Métrica: **lucro_liquido_simulado_ACU_card** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_liq_simulado%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_deducoes_impost_video_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **rresultado_operacional** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_desp_gerais_video_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **receita_liquida_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_liquido_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MargemBru** — *MMargem_bruta_actual_month, MReceita_bruta*
- [ ] Métrica: **LLucro_liquido_actual_month** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_receita_liq_video_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **LLucro_liquido** — *LLucro_liquido II, MReceita_bruta*
- [ ] Métrica: **LLucro_liquido_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **receita_bruta_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **simulador_deduc_imp** — *deducoes_actual_month, tributos_incidentes_actual_month, MReceita_bruta*
- [ ] Métrica: **variacao_custo_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_preco_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_lucro_bruto_video_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **simulador_quantidade** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_receita_bruta%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_liq** — *lucro_liquido_simulado, receita_bruta_simulado*
- [ ] Métrica: **despesas_gerais_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Valor simulador_custos** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_custo_video_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MReceita_Liquida_actual_month** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_liq_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_bruto_actual_month** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_liq_simulado_ACU%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_custo$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **simulador_rresultado_op** — *rresultado_operacional, MReceita_bruta*
- [ ] Métrica: **desp_gerais** — *despesas_gerais_simulado, receita_bruta_simulado*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `simulador_despesas_gerais` ➔ ``bi-performance.BI_PROD.SIMULADOR_DESPESAS_GERAIS``
- [ ] Tabela: `d_origem_operacao_geral` ➔ ``bi-performance.BI_PROD.D_ORIGEM_OPERACAO_GERAL``
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `medidas_simulador` ➔ ``bi-performance.BI_PROD.MEDIDAS_SIMULADOR``
- [ ] Tabela: `simulador_quantidade` ➔ ``bi-performance.BI_PROD.SIMULADOR_QUANTIDADE``
- [ ] Tabela: `simulador_custos` ➔ ``bi-performance.BI_PROD.SIMULADOR_CUSTOS``
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `d_mascara_DRE` ➔ ``bi-performance.BI_PROD.D_MASCARA_DRE``
- [ ] Tabela: `simulador_preco` ➔ ``bi-performance.BI_PROD.SIMULADOR_PRECO``