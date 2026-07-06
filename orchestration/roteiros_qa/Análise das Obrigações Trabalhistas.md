# Roteiro de Validação de QA — Análise das Obrigações Trabalhistas

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — Análise das Obrigações Trabalhistas

### 📋 A. Objetivo da Tela
A página `Análise das Obrigações Trabalhistas` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
Ela responde a perguntas-chave de negócio, fornecendo visão gerencial e operacional sobre os dados.

### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)
- [ ] Módulo/Gráfico: **Período Atual** (card)
- [ ] Módulo/Gráfico: **Período Anterior** (card)
- [ ] Módulo/Gráfico: **Ano Anterior** (card)

### 🔍 C. Segmentadores e Filtros Específicos
- [ ] Filtro: **Segmentador de Múltiplos** (Campo: `Múltiplos`)

### 📈 D. Regras de Negócio e Métricas Críticas
- [ ] Métrica: **PASSCIR_Obrigacoes_TrabalhistasLM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **PASSCIR_Obrigacoes_TrabalhistasLY** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **PASSCIR_Obrigacoes_Trabalhistas_Actual_Month** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **PASSCIR_Obrigacoes_Trabalhistas** — *PASSCIR_Obrigacoes_Trabalhistas_Actual_Month, ssomapasscircu*
- [ ] Métrica: **Ano_Mes_Anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_atual** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **analise_espec_geral** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **PASSCIR_Obrigacoes_Trabalhistas** — *PASSCIR_Obrigacoes_Trabalhistas*
- [ ] Métrica: **periodo_anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **passcirObrigacoesTrabalhistasAcu_somapassAcuAnoanterior** — *Validar cálculo e exibição do valor.*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `F_analise_especialistas` ➔ ``bi-performance.BI_PROD.F_ANALISE_ESPECIALISTAS``
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``