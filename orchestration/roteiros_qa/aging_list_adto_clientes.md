# Roteiro de Validação de QA — aging_list_adto_clientes

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — aging_list_adto_clientes

### 📋 A. Objetivo da Tela
A página `aging_list_adto_clientes` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
Ela responde a perguntas-chave de negócio, fornecendo visão gerencial e operacional sobre os dados.

### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)
- [ ] Validar a presença de todos os módulos e tabelas da tela.

### 🔍 C. Segmentadores e Filtros Específicos
- [ ] Filtro: **Segmentador de Múltiplos** (Campo: `Múltiplos`)

### 📈 D. Regras de Negócio e Métricas Críticas
- [ ] Métrica: **periodo_atual_aging** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **total_valor_pendente** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MesMaisAntigo** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%var_adto_clientes** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **adiantamento_clientes_actual_month** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **adiantamento_clientes_LM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_anterior_aging** — *Validar cálculo e exibição do valor.*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `d_origem_operacao_aging` ➔ ``bi-performance.BI_PROD.D_ORIGEM_OPERACAO_AGING``
- [ ] Tabela: `F_analise_especialistas` ➔ ``bi-performance.BI_PROD.F_ANALISE_ESPECIALISTAS``
- [ ] Tabela: `d_aging_list_adto` ➔ ``bi-performance.BI_PROD.D_AGING_LIST_ADTO``
- [ ] Tabela: `balancetenew` ➔ ``bi-performance.BI_PROD.BALANCETENEW``
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `F_Aging_List_Adiantamentos_Clientes` ➔ ``bi-performance.BI_PROD.F_AGING_LIST_ADIANTAMENTOS_CLIENTES``
- [ ] Tabela: `medidas_aginglist` ➔ ``bi-performance.BI_PROD.MEDIDAS_AGINGLIST``
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``