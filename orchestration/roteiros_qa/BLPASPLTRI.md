# Roteiro de Validação de QA — BLPASPLTRI

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — BLPASPLTRI

### 📋 A. Objetivo da Tela
A página `BLPASPLTRI` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
Ela responde a perguntas-chave de negócio, fornecendo visão gerencial e operacional sobre os dados.

### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)
- [ ] Módulo/Gráfico: **Empréstimos e Financiamentos** (clusteredColumnChart)
- [ ] Módulo/Gráfico: **Curto Prazo X Longo Prazo** (clusteredColumnChart)
- [ ] Módulo/Gráfico: **Totais dos Passivos** (clusteredColumnChart)

### 🔍 C. Segmentadores e Filtros Específicos
- [ ] Filtro: **Segmentador de Múltiplos** (Campo: `Múltiplos`)

### 📈 D. Regras de Negócio e Métricas Críticas
- [ ] Métrica: **eemprestEFinanc_CP** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **patrimonioLiq** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **PASSCIR_Fornecedores** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **eemprestEFinanc_LP** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Saldo_Trimestral_bn** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **BL_PASSCIR_total_passivo_circulante** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **totpassivo** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **BL_PASSNCIR_total_passivo_n_circulante** — *Validar cálculo e exibição do valor.*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `d_mascara_passivo_pl_teste` ➔ ``bi-performance.BI_PROD.D_MASCARA_PASSIVO_PL_TESTE``
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `balancetenew` ➔ ``bi-performance.BI_PROD.BALANCETENEW``
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``