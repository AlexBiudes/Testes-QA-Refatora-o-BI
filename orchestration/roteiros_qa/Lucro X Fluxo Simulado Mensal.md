# Roteiro de Validação de QA — Lucro X Fluxo Simulado Mensal

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — Lucro X Fluxo Simulado Mensal

### 📋 A. Objetivo da Tela
A página `Lucro X Fluxo Simulado Mensal` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
Ela responde a perguntas-chave de negócio, fornecendo visão gerencial e operacional sobre os dados.

### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)
- [ ] Módulo/Gráfico: **Período Atual** (card)
- [ ] Módulo/Gráfico: **Período Anterior** (card)

### 🔍 C. Segmentadores e Filtros Específicos
- [ ] Filtro: **Segmentador de Múltiplos** (Campo: `Múltiplos`)

### 📈 D. Regras de Negócio e Métricas Críticas
- [ ] Métrica: **cfs_variacao_lucro_bruto_cx_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **CCusto_grafico** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **cfs_variacao_fornecedores_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **cfs_lucro_de_cx_oper_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **cfs_variacao_fornec_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **cfs_outros_itens_de_lucro** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **cfs_lucro_mantido_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **switch_cfs_outros_itens_fluco_cx** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **contas receber** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Fornecedores liquidos** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **cfs_variacao_clientes_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **cfs_fluxo_caixa_liq_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **cfs_outras_saidas_de_caixa** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **ATCIR_Estoques** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **cfs_variacao_clientes_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **switch_cfs_fluxo_de_caixa_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **switch_cfs_outros_itens** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **VendasANOMenosDevACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **cfs_variacao_lucro_bruto_cx_sinal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **switch_cfs_lucro_de_caixa_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Ano_Mes_Anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **simulador_quantidade** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **cfs_fluxo_caixa_operac_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_atual** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **GIRODOESTOQUELM** — *Validar cálculo e exibição do valor.*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `simulador_despesas_gerais` ➔ ``bi-performance.BI_PROD.SIMULADOR_DESPESAS_GERAIS``
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `Simulador_PMR` ➔ ``bi-performance.BI_PROD.SIMULADOR_PMR``
- [ ] Tabela: `lucro_de_caixa_outros` ➔ ``bi-performance.BI_PROD.LUCRO_DE_CAIXA_OUTROS``
- [ ] Tabela: `Simulador_PME` ➔ ``bi-performance.BI_PROD.SIMULADOR_PME``
- [ ] Tabela: `simulador_quantidade` ➔ ``bi-performance.BI_PROD.SIMULADOR_QUANTIDADE``
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `fluxo_de_caixa_cfs` ➔ ``bi-performance.BI_PROD.FLUXO_DE_CAIXA_CFS``
- [ ] Tabela: `Simulador PMP` ➔ ``bi-performance.BI_PROD.SIMULADOR PMP``
- [ ] Tabela: `simulador_custos` ➔ ``bi-performance.BI_PROD.SIMULADOR_CUSTOS``
- [ ] Tabela: `medidas_simulador` ➔ ``bi-performance.BI_PROD.MEDIDAS_SIMULADOR``
- [ ] Tabela: `simulador_preco` ➔ ``bi-performance.BI_PROD.SIMULADOR_PRECO``
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `lucro_de_caixa` ➔ ``bi-performance.BI_PROD.LUCRO_DE_CAIXA``
- [ ] Tabela: `fluxo_de_caixa_outros` ➔ ``bi-performance.BI_PROD.FLUXO_DE_CAIXA_OUTROS``
- [ ] Tabela: `medidas_cfs` ➔ ``bi-performance.BI_PROD.MEDIDAS_CFS``
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``