# Roteiro de Validação de QA — Volumetria

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — Volumetria

### 📋 A. Objetivo da Tela
A página `Volumetria` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
Ela responde a perguntas-chave de negócio, fornecendo visão gerencial e operacional sobre os dados.

### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)
- [ ] Módulo/Gráfico: **botao_por_documento** (shape)
- [ ] Módulo/Gráfico: **titulo_volumetria** (textbox)
- [ ] Módulo/Gráfico: **tabela_volum_documento** (pivotTable)
- [ ] Módulo/Gráfico: **tabela_volum_geral** (pivotTable)

### 🔍 C. Segmentadores e Filtros Específicos
- [ ] Filtro: **Segmentador de Múltiplos** (Campo: `Múltiplos`)

### 📈 D. Regras de Negócio e Métricas Críticas
- [ ] Métrica: **volumetria_balancetenew** — *Validar cálculo e exibição do valor.*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `f_receitas_open` ➔ ``bi-performance.BI_PROD.F_RECEITAS_OPEN``
- [ ] Tabela: `Volumetria` ➔ ``bi-performance.BI_PROD.VOLUMETRIA``
- [ ] Tabela: `F_Aging_List_Adiantamentos_Clientes` ➔ ``bi-performance.BI_PROD.F_AGING_LIST_ADIANTAMENTOS_CLIENTES``
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `F_Aging_List_Contas_Pagar` ➔ ``bi-performance.BI_PROD.F_AGING_LIST_CONTAS_PAGAR``
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `Relatorio_Custos` ➔ ``bi-performance.BI_PROD.RELATORIO_CUSTOS``
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `F_estoques_ABC` ➔ ``bi-performance.BI_PROD.F_ESTOQUES_ABC``
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `F_Aging_List_Contas_Receber` ➔ ``bi-performance.BI_PROD.F_AGING_LIST_CONTAS_RECEBER``
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `balancetenew` ➔ ``bi-performance.BI_PROD.BALANCETENEW``
- [ ] Tabela: `F_Aging_List_Adiantamentos_Fornecedores` ➔ ``bi-performance.BI_PROD.F_AGING_LIST_ADIANTAMENTOS_FORNECEDORES``