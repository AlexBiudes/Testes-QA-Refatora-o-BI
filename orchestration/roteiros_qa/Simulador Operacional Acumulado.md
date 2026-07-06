# Roteiro de Validação de QA — Simulador Operacional Acumulado

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — Simulador Operacional Acumulado

### 📋 A. Objetivo da Tela
A página `Simulador Operacional Acumulado` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
Ela responde a perguntas-chave de negócio, fornecendo visão gerencial e operacional sobre os dados.

### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)
- [ ] Módulo/Gráfico: **Filtro Origem Operação** (slicer)

### 🔍 C. Segmentadores e Filtros Específicos
- [ ] Filtro: **Segmentador de Múltiplos** (Campo: `Múltiplos`)

### 📈 D. Regras de Negócio e Métricas Críticas
- [ ] Métrica: **lucro_bruto** — *lucro_bruto_simulado_ACU, receita_bruta_simulado_acu*
- [ ] Métrica: **simulador_switch_DRE** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_liquido_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **simulador_receita_liq** — *MReceita_Liquida_ACU, MReceita_Bruta_ACU*
- [ ] Métrica: **Valor simulador_desp_gerais_acumulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **LLucro_liquido_actual_month** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_liq_simulado%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_receita_liq_video_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MReceita_Bruta_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_receita_liq_ACU$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_liquido_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_custo_video_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_lucro_liquido_video_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **LLucro_liquido** — *LLucro_liquido_ACU, MReceita_Bruta_ACU*
- [ ] Métrica: **deducoes_impostos_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_liquido_card** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_liquido_simulado_card** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_lucro_bruto_video_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Valor simulador_custo_acumulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_deducoes$_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **despesas_gerais_acu** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_bruto$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **CCusto** — *CCusto_ACU, MReceita_Bruta_ACU*
- [ ] Métrica: **simulador_rresultado_op** — *rresultado_operacional_ACU, MReceita_Bruta_ACU*
- [ ] Métrica: **lucro_liq** — *lucro_liquido_simulado_ACU, receita_bruta_simulado_acu*
- [ ] Métrica: **var_lucro_liq_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_liq_simulado_ACU%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_receita_bruta_ACU%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **deduc_imp** — *deducoes_impostos_simulado_ACU, receita_bruta_simulado_acu*
- [ ] Métrica: **variacao_preco_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%margemBruAcu** — *MMargem_Bruta_ACU, MReceita_Bruta_ACU*
- [ ] Métrica: **custo_sim** — *custo_simulado_ACU, receita_bruta_simulado_acu*
- [ ] Métrica: **deducoes_impostos_acu** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_custo_ACU$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **LLucro_liquido_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_bruto_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_bruto_ACU$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_liquido_simulado_ACU_card** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **rresultado_operacional_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **receita_bruta_simulado_acu** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **despesas_gerais_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_desp_gerais_video_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_receita_bruta_video_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MReceita_Liquida_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_custo_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **desp_gerais** — *despesas_gerais_acu, MReceita_Bruta_ACU*
- [ ] Métrica: **Valor simulador_qtd_acumulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_despesas_gerais_ACU$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_quantid_simulado_acu** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_operacional_ACU$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **simulador_desp_gerais** — *despesas_gerais_acu, MReceita_Bruta_ACU*
- [ ] Métrica: **receita_liquida_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Valor simulador_preco_acumulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **custo_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_op** — *lucro_operacional_simulado_ACU, receita_bruta_simulado_acu*
- [ ] Métrica: **variacao_lucro_operacional_video_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_deducoes_impost_video_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_despesas_gerais$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_liq_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **receita_liq** — *receita_liquida_simulado_ACU, receita_bruta_simulado_acu*
- [ ] Métrica: **MMargem_Bruta_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **lucro_operacional_simulado_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **CCusto_ACU_normal_card_posit** — *Validar cálculo e exibição do valor.*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `d_mascara_DRE` ➔ ``bi-performance.BI_PROD.D_MASCARA_DRE``
- [ ] Tabela: `simulador_desp_gerais_acumulado` ➔ ``bi-performance.BI_PROD.SIMULADOR_DESP_GERAIS_ACUMULADO``
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `simulador_custo_acumulado` ➔ ``bi-performance.BI_PROD.SIMULADOR_CUSTO_ACUMULADO``
- [ ] Tabela: `d_origem_operacao_geral` ➔ ``bi-performance.BI_PROD.D_ORIGEM_OPERACAO_GERAL``
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `simulador_qtd_acumulado` ➔ ``bi-performance.BI_PROD.SIMULADOR_QTD_ACUMULADO``
- [ ] Tabela: `medidas_simulador` ➔ ``bi-performance.BI_PROD.MEDIDAS_SIMULADOR``
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `simulador_preco_acumulado` ➔ ``bi-performance.BI_PROD.SIMULADOR_PRECO_ACUMULADO``
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``