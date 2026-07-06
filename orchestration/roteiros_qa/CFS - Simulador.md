# Roteiro de Validação de QA — CFS - Simulador

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — CFS - Simulador

### 📋 A. Objetivo da Tela
A página `CFS - Simulador` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
Ela responde a perguntas-chave de negócio, fornecendo visão gerencial e operacional sobre os dados.

### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)
- [ ] Módulo/Gráfico: **Período Atual** (card)
- [ ] Módulo/Gráfico: **Período Anterior** (card)
- [ ] Módulo/Gráfico: **Botão_voltar** (actionButton)

### 🔍 C. Segmentadores e Filtros Específicos
- [ ] Filtro: **Segmentador de Múltiplos** (Campo: `Múltiplos`)

### 📈 D. Regras de Negócio e Métricas Críticas
- [ ] Métrica: **GIRODOESTOQUELM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **cfs_impacto_lucro_op** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **cfs_red_dias_estoque** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **cfs_POO_receita_bruta** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **vendas_menos_deducoes_aging** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **cfs_custos_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **cfs_gastos_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **cfs_sua_posicao_ajustada** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **prazo_medio_giro_estoque_aging** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **cfs_receita_simulada** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **ATCIR_Estoques** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **analise_espec_geral** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **ATCIR_Estoques_aging** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **prazo_medio_contas_pagar_misto_aging_balancete_LM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Fornecedores liquidos** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Ano_Mes_Anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **CCusto_grafico** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **prazo_medio_contas_receber_misto_aging_balancete** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **cfs_margem_simulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **prazo_medio_contas_receber_aging** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **cfs_poo_fluxo_de_caixa_liq** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **clientes_aging** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **prazo_medio_giro_estoque_aging_LM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **cfs_reduc_dias_CR** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **rresultado_operacional_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **prazo_medio_contas_pagar_aging** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_atual** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Compras no ano_aging** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **cfs_aumento_dias_CP** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **fornecedores_aging** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **contas receber** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **prazo_medio_pgto_misto_aging_balancete** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **prazo_medio_contas_receber_misto_LM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **VendasANOMenosDevACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **CCusto_ACU_Aging_grafico** — *Validar cálculo e exibição do valor.*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `poo_cfs_red_dias_estoque` ➔ ``bi-performance.BI_PROD.POO_CFS_RED_DIAS_ESTOQUE``
- [ ] Tabela: `medidas_cfs` ➔ ``bi-performance.BI_PROD.MEDIDAS_CFS``
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `POOmargem` ➔ ``bi-performance.BI_PROD.POOMARGEM``
- [ ] Tabela: `POOcustos` ➔ ``bi-performance.BI_PROD.POOCUSTOS``
- [ ] Tabela: `POOgastos` ➔ ``bi-performance.BI_PROD.POOGASTOS``
- [ ] Tabela: `poo_cfs_aumento_dias_CP` ➔ ``bi-performance.BI_PROD.POO_CFS_AUMENTO_DIAS_CP``
- [ ] Tabela: `d_origem_operacao_geral` ➔ ``bi-performance.BI_PROD.D_ORIGEM_OPERACAO_GERAL``
- [ ] Tabela: `medidas_aginglist` ➔ ``bi-performance.BI_PROD.MEDIDAS_AGINGLIST``
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `poo_red_dias_CR` ➔ ``bi-performance.BI_PROD.POO_RED_DIAS_CR``
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `d_grupo_contas_analise_espec` ➔ ``bi-performance.BI_PROD.D_GRUPO_CONTAS_ANALISE_ESPEC``
- [ ] Tabela: `POOreceita` ➔ ``bi-performance.BI_PROD.POORECEITA``
- [ ] Tabela: `F_analise_especialistas` ➔ ``bi-performance.BI_PROD.F_ANALISE_ESPECIALISTAS``
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``