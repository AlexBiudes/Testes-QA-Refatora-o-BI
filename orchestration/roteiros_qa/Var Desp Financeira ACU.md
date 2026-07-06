# Roteiro de Validação de QA — Var Desp Financeira ACU

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — Var Desp Financeira ACU

### 📋 A. Objetivo da Tela
A página `Var Desp Financeira ACU` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
Ela responde a perguntas-chave de negócio, fornecendo visão gerencial e operacional sobre os dados.

### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)
- [ ] Módulo/Gráfico: **Período Anterior** (kpi)
- [ ] Módulo/Gráfico: **Período Atual** (kpi)
- [ ] Módulo/Gráfico: **Despesas** (clusteredColumnChart)
- [ ] Módulo/Gráfico: **Acumulado Período Anterior** (card)
- [ ] Módulo/Gráfico: **Acumulado Período Atual** (kpi)

### 🔍 C. Segmentadores e Filtros Específicos
- [ ] Filtro: **Segmentador de Múltiplos** (Campo: `Múltiplos`)

### 📈 D. Regras de Negócio e Métricas Críticas
- [ ] Métrica: **periodo_atual** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **resultado_financeiro** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DespesaPessoal** — *DespesaPessoal*
- [ ] Métrica: **despesaPessoalAcu_receiliq_acu** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaPessoal_actual_month** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesa_com_pessoal_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Ano_Mes_Anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **HTMLFraseTipoResultado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **resultado_financeiro** — *resultado_financeiro_actual_month, MReceita_Liquida_actual_month*
- [ ] Métrica: **resultado_financeiro_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **despesaope** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaPessoal_MesAnterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaPessoal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **resultado_financeiro** — *resultado_financeiro_ACU_LY, MReceita_Liquida_Acumulada_LY*
- [ ] Métrica: **variacao_resultado_financeiro_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaPessoal_acu_anoAnterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaPessoalLM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%DespesaPessoalvsanterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DespesaPessoal** — *DDespesaPessoal, MReceita_Liquida*
- [ ] Métrica: **resultado_financeiro_ACU_LY** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **resultado_financeiro** — *resultado_financeiro_LM, MReceita_Liquida_LM, resultado_financeiro*
- [ ] Métrica: **resultado_financeiro_LM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **despesaPessoalAcu_receiliq_acuAnoanterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **tipo_resultado_card** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **resultado_financeiro** — *resultado_financeiro_ACU, MReceita_Liquida_ACU*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `d_plano_dre` ➔ ``bi-performance.BI_PROD.D_PLANO_DRE``
- [ ] Tabela: `balancetenew` ➔ ``bi-performance.BI_PROD.BALANCETENEW``
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `Resultado Financeiro` ➔ ``bi-performance.BI_PROD.RESULTADO FINANCEIRO``