# Roteiro de Validação de QA — MC - Evolução das Despesas

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — MC - Evolução das Despesas

### 📋 A. Objetivo da Tela
A página `MC - Evolução das Despesas` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
Ela responde a perguntas-chave de negócio, fornecendo visão gerencial e operacional sobre os dados.

### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)
- [ ] Módulo/Gráfico: **Período Atual** (kpi)
- [ ] Módulo/Gráfico: **Período Anterior** (kpi)
- [ ] Módulo/Gráfico: **Acumulado Período Atual** (kpi)
- [ ] Módulo/Gráfico: **Acumulado Período Anterior** (kpi)
- [ ] Módulo/Gráfico: **bota_tendencias** (image)

### 🔍 C. Segmentadores e Filtros Específicos
- [ ] Filtro: **Segmentador de Múltiplos** (Campo: `Múltiplos`)

### 📈 D. Regras de Negócio e Métricas Críticas
- [ ] Métrica: **Ano_Mes_Anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DespesaOutrosAcu_ReceitaLiqAcuAnoAnterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaADMACUanoAnterior_MC** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesa_Comercial_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaNaoControladas_actual_month** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaADM_MC** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%DespesaControladas** — *%DespesaControladas*
- [ ] Métrica: **%DespesaNaoControladas** — *DDespesaNaoControladas_MC, MReceita_Liquida*
- [ ] Métrica: **DespesaComercial** — *DespesaComercial*
- [ ] Métrica: **DDespesa_outras_acu_LY** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaADMLM_MC** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaNaoControladas_ACU_MC** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DespesaPessoal** — *DespesaPessoal*
- [ ] Métrica: **DDespesa_outras_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%DespesaNaoControladasAcu_ReceitaLiqAcu_MC** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DespesaOutrosAcu_ReceitaLiqAcu** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%DespesaControladasAcu_ReceitaLiqAcu** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DespesaADMAcu_receiliq_acuAnoanterior_MC** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesa_com_pessoal_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaNaoControladas_ACUanoAnterior_MC** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DespesaADMAcu_receiliq_acu_MC** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaControladas_LM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DespesaComercial** — *DDespesaComercial_Actual_month, MReceita_Liquida_actual_month*
- [ ] Métrica: **DespesaComercialAcu_receiliq_acuAnoanterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaPessoal_acu_anoAnterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesa_outras_LM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DespesaOutros** — *DDespesa_outras, MReceita_Liquida*
- [ ] Métrica: **%DespesaControladasAcu_ReceitaLiqAcuAnoAnterior_MC** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%DespesaControladas** — *DDespesaControladas_MCD, MReceita_Liquida*
- [ ] Métrica: **periodo_atual** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DespesaADM** — *DDespesaADM_MC, MReceita_Liquida*
- [ ] Métrica: **DDespesaControladas_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesa_outras** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **despesaPessoalAcu_receiliq_acuAnoanterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaNaoControladas_LM_MC** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DespesaComercialAcu_receiliq_acu** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DespesaPessoal** — *DDespesaPessoal, MReceita_Liquida*
- [ ] Métrica: **DespesaADM** — *DespesaADM*
- [ ] Métrica: **DDespesa_com_acu_LY** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaPessoal** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaPessoalLM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaControladas_ACUanoAnterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DespesaOutros** — *DespesaOutros*
- [ ] Métrica: **%DespesaNaoControladas** — *%DespesaNaoControladas*
- [ ] Métrica: **DDespesaADMACU_MC** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%DespesaNaoControladasAcu_ReceitaLiqAcuAnoAnterior_MC** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaComercial_contratual** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **despesaPessoalAcu_receiliq_acu** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaComercialLM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaControladas_MCD** — *Validar cálculo e exibição do valor.*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``