# Roteiro de Validação de QA — Indices de Rentabilidade

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — Indices de Rentabilidade

### 📋 A. Objetivo da Tela
A página `Indices de Rentabilidade` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
Ela responde a perguntas-chave de negócio, fornecendo visão gerencial e operacional sobre os dados.

### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)
- [ ] Módulo/Gráfico: **botao variacao** (image)
- [ ] Módulo/Gráfico: **botao tendencia** (image)

### 🔍 C. Segmentadores e Filtros Específicos
- [ ] Filtro: **Segmentador de Múltiplos** (Campo: `Múltiplos`)

### 📈 D. Regras de Negócio e Métricas Críticas
- [ ] Métrica: **variacao_ebitda$_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_ebitda$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%gastos_gerais** — *%gastos_gerais*
- [ ] Métrica: **EEbitda_ACU_LY** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **dif_var_margem_brutaACU_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **LLucro_liquido_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **diferenca_variacao_receita_bruta%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%Resultado_Op** — *rresultado_operacional, MReceita_bruta*
- [ ] Métrica: **var_%Resultado_Op** — *%Resultado_Op_ACU*
- [ ] Métrica: **variacao_margem_bruta%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MReceita_Bruta_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%Resultado_Op_ACU** — *rresultado_operacional_ACU, MReceita_Bruta_ACU*
- [ ] Métrica: **variacao_lucro_liq** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_atual_mes_ano** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%margem_bruta** — *%margem_bruta*
- [ ] Métrica: **rresultado_operacionalLM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_receita_bruta$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_%resultado_op** — *var_%Resultado_Op*
- [ ] Métrica: **var_lucro_liq_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_receita_bruta$_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MReceita_bruta_acu_LY** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_ebitda%_ACU_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MReceita_bruta** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_variacao_ebitda%_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_resultado_operacional** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_%gastos_gerais** — *%gastos_gerais*
- [ ] Métrica: **%Resultado_Op_ACU** — *rresultado_operacional_ACU_LY, MReceita_bruta_acu_LY*
- [ ] Métrica: **variacao_margem_bruta_sinal** — *receita_bruta, %margem_bruta*
- [ ] Métrica: **variacao_ebitda%_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **gastos_gerais_ACU_LY** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_receita_brutaLM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_receita_bruta_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_margem_bruta$_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%LLucro_liquido_acu** — *LLucro_liquido_ACU, MReceita_Bruta_ACU*
- [ ] Métrica: **variacao_ebitda_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_%Resultado_Op** — *%Resultado_Op*
- [ ] Métrica: **periodo_anterior_mes_ano** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_gastos_gerais$_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%lucro_liq** — *%lucro_liq*
- [ ] Métrica: **variacao_%gastos_gerais_ACU_sinal** — *receita_bruta_ACU*
- [ ] Métrica: **MMargem_brutaLM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **rresultado_operacional_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_ebitda%_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **diferenca_%LLucro_liquido_acu** — *%LLucro_liquido_acu*
- [ ] Métrica: **variacao_receita_bruta_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_ebitda%_LM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **EEbitda_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **LLucro_liquido_acu_LY** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_resultado_operacional_ACU_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **gastos_gerais_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_margem_video** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_variacao_ebitda%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **diferenca_variacao_margem_bruta%_ACU** — *receita_bruta_ACU, %margem_bruta*
- [ ] Métrica: **gastos_gerais$_LM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%Resultado_Op** — *%Resultado_Op*
- [ ] Métrica: **%LLucro_liquido_acu_LY** — *LLucro_liquido_acu_LY, MReceita_Bruta_Acumulada_LY*
- [ ] Métrica: **dif_var_%receita_brutaACU_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Mreceita_bruta_LM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_receita_bruta_ACU_LY** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MMargem_Bruta_acu_LY** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **EEBITDA_actual_month** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **rresultado_operacional_ACU_LY** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%lucro_liq** — *LLucro_liquido, MReceita_bruta*
- [ ] Métrica: **variacao_ebitda%_ACU_LY** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_gastos_gerais_ACU_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **EEbitdaLM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_lucro_liq_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **empresa_selecionada_ou_grupo** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_resultado_operacional_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%gastos_gerais** — *gastos_gerais_ACU, MReceita_Bruta_ACU*
- [ ] Métrica: **%gastos_gerais** — *gastos_gerais$, MReceita_bruta*
- [ ] Métrica: **var_%lucro_liq** — *%lucro_liq*
- [ ] Métrica: **%margem_bruta** — *MMargem_Bruta_ACU, MReceita_Bruta_ACU*
- [ ] Métrica: **variacao_gastos_gerais** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_liq%_ACU_sinal** — *receita_bruta_acu*
- [ ] Métrica: **%margem_bruta** — *MMargem_bruta_actual_month, MReceita_bruta*
- [ ] Métrica: **variacao_receita_bruta** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_resultado_operacional_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_%gastos_gerais_sinal** — *receita_bruta*
- [ ] Métrica: **LLucro_liquido** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MMargem_bruta_actual_month** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **gastos_gerais$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_lucro_liq_ACU_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **LLucro_liquidoLM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **rresultado_operacional** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MMargem_Bruta_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_gastos_gerais_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_ebitda%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_ebitda_ACU_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **diferenca_variacao_receita_bruta%_ACU** — *Validar cálculo e exibição do valor.*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``