# Roteiro de Validação de QA — Componentes do Passivo Circulante

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — Componentes do Passivo Circulante

### 📋 A. Objetivo da Tela
A página `Componentes do Passivo Circulante` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
Ela responde a perguntas-chave de negócio, fornecendo visão gerencial e operacional sobre os dados.

### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)
- [ ] Módulo/Gráfico: **Período Atual** (card)
- [ ] Módulo/Gráfico: **Período Anterior** (card)
- [ ] Módulo/Gráfico: **Ano Anterior** (card)

### 🔍 C. Segmentadores e Filtros Específicos
- [ ] Filtro: **Segmentador de Múltiplos** (Campo: `Múltiplos`)

### 📈 D. Regras de Negócio e Métricas Críticas
- [ ] Métrica: **passcircu** — *passcircu*
- [ ] Métrica: **eemprestEFinanc_CP** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Balanco_Passivo_PL_PASSCIR_Debitos_Diversos** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **ssomapasscircu_actual_month** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **ssomapasscircuLM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **ssomapasscircuLY** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **BL_PASSCIR_Fornecedores** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **PASSCIR_Obrigacoes_Trabalhistas_Actual_Month** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **BL_PASSCIR_outras_contas_a_pagar_CP** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **BL_PASSCIR_Obrigacoes_Tributarias** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **passcircu** — *ssomapasscircu_actual_month, totpassivo II*
- [ ] Métrica: **Ano_Mes_Anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_atual** — *Validar cálculo e exibição do valor.*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``