# Roteiro de Validação de QA — Análise dos Empréstimos e Financiamentos haikar

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — Análise dos Empréstimos e Financiamentos haikar

### 📋 A. Objetivo da Tela
A página `Análise dos Empréstimos e Financiamentos haikar` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
Ela responde a perguntas-chave de negócio, fornecendo visão gerencial e operacional sobre os dados.

### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)
- [ ] Módulo/Gráfico: **Empréstimos e Financiamentos** (columnChart)
- [ ] Módulo/Gráfico: **Totais** (columnChart)
- [ ] Módulo/Gráfico: **Juros Pagos** (columnChart)

### 🔍 C. Segmentadores e Filtros Específicos
- [ ] Filtro: **Segmentador de Múltiplos** (Campo: `Múltiplos`)

### 📈 D. Regras de Negócio e Métricas Críticas
- [ ] Métrica: **analise_espec_geral** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **totpassivo** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **juros** — *juros*
- [ ] Métrica: **TotalJuros_emprestimos** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Emprestimos_CP** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Ano_Mes_Anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_atual** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **emprestimos_LP** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **emprestimos_CP_LM floorplan** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **financiamentos_CP_LM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **eemprestEFinanc_LP** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **ssomaemprestEfinan** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **juros** — *TotalJuros_emprestimos, emprestimos_total*
- [ ] Métrica: **emprest_partes_relacionadas_LM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **emprestimos_CP_LM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **TotalJuros_emprestimos_LM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **emprestimos_LP_LM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **financiamentos_LP_LM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **emprest_partes_relacionadas** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **TotalJuros_financiamentos** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **juros** — *TotalJuros_financiamentos, financiamentos_total*
- [ ] Métrica: **financiamentos_LP** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **TotalJuros_financiamentos_LM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Ebitda_despesa_financeira** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Emprestimos_CP_floorplan_haikar** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **financiamentos_CP** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **ssoma_emprestEFinanc_LM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **eemprestEFinanc_CP** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **TotalJuros** — *Validar cálculo e exibição do valor.*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `d_contas_analise_espec` ➔ ``bi-performance.BI_PROD.D_CONTAS_ANALISE_ESPEC``
- [ ] Tabela: `F_analise_especialistas` ➔ ``bi-performance.BI_PROD.F_ANALISE_ESPECIALISTAS``
- [ ] Tabela: `balancetenew` ➔ ``bi-performance.BI_PROD.BALANCETENEW``
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``