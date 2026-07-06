# Roteiro de Validação de QA — valuation

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — valuation

### 📋 A. Objetivo da Tela
A página `valuation` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
Ela responde a perguntas-chave de negócio, fornecendo visão gerencial e operacional sobre os dados.

### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)
- [ ] Módulo/Gráfico: **Valuation Atual** (card)
- [ ] Módulo/Gráfico: **Gap Valuation** (card)

### 🔍 C. Segmentadores e Filtros Específicos
- [ ] Filtro: **Segmentador de Múltiplos** (Campo: `Múltiplos`)

### 📈 D. Regras de Negócio e Métricas Críticas
- [ ] Métrica: **MesMaisAntigo** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **valuation_esperado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Gap_valuation** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **ajuste_ebitda_card** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **EBITDA_ajustado_** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Valor_Bruto_do_negocio** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **ebitda_medio_CFS** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_atual** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Multiplo_card** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Valuation** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **divida_liquida** — *Validar cálculo e exibição do valor.*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `Valuation` ➔ ``bi-performance.BI_PROD.VALUATION``
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``