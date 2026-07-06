# Roteiro de Validação de QA — Análise SG&A

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — Análise SG&A

### 📋 A. Objetivo da Tela
A página `Análise SG&A` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
Ela responde a perguntas-chave de negócio, fornecendo visão gerencial e operacional sobre os dados.

### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)
- [ ] Módulo/Gráfico: **Período Atual** (kpi)
- [ ] Módulo/Gráfico: **Período Anterior** (kpi)
- [ ] Módulo/Gráfico: **Acumulado Período Atual** (kpi)
- [ ] Módulo/Gráfico: **Período Atual** (card)

### 🔍 C. Segmentadores e Filtros Específicos
- [ ] Filtro: **Segmentador de Múltiplos** (Campo: `Múltiplos`)

### 📈 D. Regras de Negócio e Métricas Críticas
- [ ] Métrica: **periodo_atual** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **analise_g&a** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **analise_sg&a_selecionada** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **empresa_selecionada_ou_grupo** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MReceita_Liquida_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MReceita_Liquida_LM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MReceita_Liquida** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **analise_g&a_LM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **analise_sg&a_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **analise_sg&a_LM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MesMaisAntigo** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **desp_operac_ebit** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **desp_operac_ebit_actual_month** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **analise_g&a_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Ano_Mes_Anterior** — *Validar cálculo e exibição do valor.*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `analise_sg&a_ACU` ➔ ``bi-performance.BI_PROD.ANALISE_SG&A_ACU``
- [ ] Tabela: `despesas_sg&a` ➔ ``bi-performance.BI_PROD.DESPESAS_SG&A``
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `balancetenew` ➔ ``bi-performance.BI_PROD.BALANCETENEW``
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `analises_sga` ➔ ``bi-performance.BI_PROD.ANALISES_SGA``
- [ ] Tabela: `analise_sg&a_mes` ➔ ``bi-performance.BI_PROD.ANALISE_SG&A_MES``
- [ ] Tabela: `analise_sg&a_LM` ➔ ``bi-performance.BI_PROD.ANALISE_SG&A_LM``
- [ ] Tabela: `d_plano_dre` ➔ ``bi-performance.BI_PROD.D_PLANO_DRE``