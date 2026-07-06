# Roteiro de Validação de QA — Análise_espec_Despesas

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — Análise_espec_Despesas

### 📋 A. Objetivo da Tela
A página `Análise_espec_Despesas` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
Ela responde a perguntas-chave de negócio, fornecendo visão gerencial e operacional sobre os dados.

### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)
- [ ] Módulo/Gráfico: **Período Atual** (kpi)
- [ ] Módulo/Gráfico: **Período Anterior** (kpi)
- [ ] Módulo/Gráfico: **Acumulado Período Atual** (kpi)
- [ ] Módulo/Gráfico: **Acumulado Período Anterior** (card)

### 🔍 C. Segmentadores e Filtros Específicos
- [ ] Filtro: **Segmentador de Múltiplos** (Campo: `Múltiplos`)

### 📈 D. Regras de Negócio e Métricas Críticas
- [ ] Métrica: **DespesaADM** — *DespesaADM*
- [ ] Métrica: **DespesaOutrosAcu_ReceitaLiqAcuAnoAnterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaPessoal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesa_outras** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DespesaADMAcu_receiliq_acuAnoanterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaADM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DespesaADMAcu_receiliq_acu** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaComercialLM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesa_com_pessoal_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesa_com_acu_LY** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesa_outras_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesa_adm_acu** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DespesaOutrosAcu_ReceitaLiqAcu** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **despesaPessoalAcu_receiliq_acu** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_atual** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DespesaComercial** — *DespesaComercial*
- [ ] Métrica: **DDespesa_outras_acu_LY** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DespesaPessoal** — *DespesaPessoal*
- [ ] Métrica: **DDespesa_Comercial_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaPessoalLM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DespesaADM** — *DDespesaADM, MReceita_Liquida*
- [ ] Métrica: **DespesaComercialAcu_receiliq_acu** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaADMLM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaPessoal_acu_anoAnterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaComercial_contratual** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DespesaPessoal** — *DDespesaPessoal, MReceita_Liquida*
- [ ] Métrica: **DespesaComercial** — *DDespesaComercial_Actual_month, MReceita_Liquida_actual_month*
- [ ] Métrica: **analise_espec_geral** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DespesaOutros** — *DDespesa_outras, MReceita_Liquida*
- [ ] Métrica: **Ano_Mes_Anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **despesaPessoalAcu_receiliq_acuAnoanterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **desvio** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DespesaOutros** — *DespesaOutros*
- [ ] Métrica: **desvio%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesa_outras_LM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MesMaisAntigo** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesa_adm_acu_LY** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DespesaComercialAcu_receiliq_acuAnoanterior** — *Validar cálculo e exibição do valor.*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `d_despesas_clientes` ➔ ``bi-performance.BI_PROD.D_DESPESAS_CLIENTES``
- [ ] Tabela: `F_analise_especialistas` ➔ ``bi-performance.BI_PROD.F_ANALISE_ESPECIALISTAS``
- [ ] Tabela: `d_plano_dre` ➔ ``bi-performance.BI_PROD.D_PLANO_DRE``
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `balancetenew` ➔ ``bi-performance.BI_PROD.BALANCETENEW``
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `d_mascara_DRE` ➔ ``bi-performance.BI_PROD.D_MASCARA_DRE``
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `d_grupo_contas_analise_espec` ➔ ``bi-performance.BI_PROD.D_GRUPO_CONTAS_ANALISE_ESPEC``