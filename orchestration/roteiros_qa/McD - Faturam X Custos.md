# Roteiro de Validação de QA — McD - Faturam X Custos

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — McD - Faturam X Custos

### 📋 A. Objetivo da Tela
A página `McD - Faturam X Custos` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
Ela responde a perguntas-chave de negócio, fornecendo visão gerencial e operacional sobre os dados.

### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)
- [ ] Módulo/Gráfico: **Período Atual** (card)
- [ ] Módulo/Gráfico: **Período Anterior** (card)
- [ ] Módulo/Gráfico: **Total Faturamento por Loja** (pivotTable)
- [ ] Módulo/Gráfico: **Total Compras por Loja** (pivotTable)

### 🔍 C. Segmentadores e Filtros Específicos
- [ ] Filtro: **Segmentador de Múltiplos** (Campo: `Múltiplos`)

### 📈 D. Regras de Negócio e Métricas Críticas
- [ ] Métrica: **ATCIR_Estoques** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MReceita_Bruta_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_atual** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Fornecedores liquidos** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **CCusto_grafico** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Ano_Mes_Anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_custo_ACU_video%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **GIRODOESTOQUELM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **VendasANOMenosDevACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao%_receita_bruta_ACU_video** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%custos_totais** — *custo_total*
- [ ] Métrica: **contas receber** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **custo_total** — *Validar cálculo e exibição do valor.*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `medidas__relatorio_custos` ➔ ``bi-performance.BI_PROD.MEDIDAS__RELATORIO_CUSTOS``
- [ ] Tabela: `d_lojas_mcd` ➔ ``bi-performance.BI_PROD.D_LOJAS_MCD``
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``