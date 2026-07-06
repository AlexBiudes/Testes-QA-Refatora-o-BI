# Roteiro de Validação de QA — var desp comerciais

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — var desp comerciais

### 📋 A. Objetivo da Tela
A página `var desp comerciais` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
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
- [ ] Métrica: **DespesaComercialAcu_receiliq_acu** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaComercialLM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%DDespesaComercial_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DespesaComercialAcu_receiliq_acuAnoanterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Ano_Mes_Anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaComercial_MesAnterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaComercial_Actual_month** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **despesaope** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesa_com_acu_LY** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaComercial_ACU_LY** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_atual** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesa_comercial** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DespesaComercial** — *DespesaComercial*
- [ ] Métrica: **DespesaComercial** — *DDespesaComercial_Actual_month, MReceita_Liquida_actual_month*
- [ ] Métrica: **DDespesa_Comercial_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaComercial_contratual** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%DDespComercialvsanterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%DespesaPessoalvsanterior** — *Validar cálculo e exibição do valor.*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `d_despesas_clientes` ➔ ``bi-performance.BI_PROD.D_DESPESAS_CLIENTES``
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `balancetenew` ➔ ``bi-performance.BI_PROD.BALANCETENEW``
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``