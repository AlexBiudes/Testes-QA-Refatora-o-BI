# Roteiro de Validação de QA — Var outras desp

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — Var outras desp

### 📋 A. Objetivo da Tela
A página `Var outras desp` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
Ela responde a perguntas-chave de negócio, fornecendo visão gerencial e operacional sobre os dados.

### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)
- [ ] Módulo/Gráfico: **Período Anterior** (kpi)
- [ ] Módulo/Gráfico: **Período Atual** (kpi)
- [ ] Módulo/Gráfico: **Acumulado Período Atual** (card)
- [ ] Módulo/Gráfico: **Acumulado Período Anterior** (card)
- [ ] Módulo/Gráfico: **Acumulado Período Atual** (kpi)

### 🔍 C. Segmentadores e Filtros Específicos
- [ ] Filtro: **Segmentador de Múltiplos** (Campo: `Múltiplos`)

### 📈 D. Regras de Negócio e Métricas Críticas
- [ ] Métrica: **DespesaOutrosAcu_ReceitaLiqAcuAnoAnterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DespesaOutros** — *DDespesa_outras, MReceita_Liquida*
- [ ] Métrica: **DDespesa_outras_LM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DespesaOutros** — *DespesaOutros*
- [ ] Métrica: **DDespesa_outras_acu_LY** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_outras_despesas_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesa_outras** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%DDespOutrosvsanterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%DDespComercialvsanterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_outras_despesas** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesa_outras_MesAnterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **var_outras_receitas** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesa_outras_actual_month** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesa_outras_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **RReceita_outras** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DespesaOutrosAcu_ReceitaLiqAcu** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%DespesaPessoalvsanterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_atual** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Ano_Mes_Anterior** — *Validar cálculo e exibição do valor.*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `d_plano_dre` ➔ ``bi-performance.BI_PROD.D_PLANO_DRE``
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``