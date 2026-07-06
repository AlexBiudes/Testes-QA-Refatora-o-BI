# Roteiro de Validação de QA — MC - Variacao Desp Não Controladas

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — MC - Variacao Desp Não Controladas

### 📋 A. Objetivo da Tela
A página `MC - Variacao Desp Não Controladas` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
Ela responde a perguntas-chave de negócio, fornecendo visão gerencial e operacional sobre os dados.

### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)
- [ ] Módulo/Gráfico: **menu** (image)
- [ ] Módulo/Gráfico: **fundo_menu** (shape)
- [ ] Módulo/Gráfico: **botão_menu** (image)
- [ ] Módulo/Gráfico: **Período Anterior** (kpi)
- [ ] Módulo/Gráfico: **Período Atual** (kpi)
- [ ] Módulo/Gráfico: **Acumulado Período Anterior** (kpi)
- [ ] Módulo/Gráfico: **Acumulado Período Atual** (kpi)

### 🔍 C. Segmentadores e Filtros Específicos
- [ ] Filtro: **Segmentador de Múltiplos** (Campo: `Múltiplos`)

### 📈 D. Regras de Negócio e Métricas Críticas
- [ ] Métrica: **%DespesaNaoControladas** — *DDespesaNaoControladas_MC, MReceita_Liquida*
- [ ] Métrica: **%DespesaNaoControladasAcu_ReceitaLiqAcuAnoAnterior_MC** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesa_com_pessoal_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%DDespNaoControladas_atual** — *DDespesaNaoControladas_actual_month, DDespesaNaoControladas_MesAnterior_MC, DDespesaNaoControladas_MesAnterior_MC*
- [ ] Métrica: **%Despesa_pessoal_anterior_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaNaoControladas_LM_MC** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%DespesaNaoControladasAcu_ReceitaLiqAcu_MC** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_atual** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaPessoal_acu_anoAnterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%DespesaPessoalvsanterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Ano_Mes_Anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaNaoControladas_ACU_MC** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%DDespNaoControladas_Acu_atual** — *DDespesaNaoControladas_ACU_MC, DDespesaNaoControladas_ACUanoAnterior_MC, DDespesaNaoControladas_ACUanoAnterior_MC*
- [ ] Métrica: **DDespesaNaoControladas_ACUanoAnterior_MC** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%DespesaNaoControladas** — *%DespesaNaoControladas*
- [ ] Métrica: **DDespesaNaoControladas_MC** — *Validar cálculo e exibição do valor.*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `d_plano_dre` ➔ ``bi-performance.BI_PROD.D_PLANO_DRE``
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `balancetenew` ➔ ``bi-performance.BI_PROD.BALANCETENEW``