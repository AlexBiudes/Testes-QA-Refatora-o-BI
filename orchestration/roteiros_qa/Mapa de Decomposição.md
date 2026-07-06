# Roteiro de Validação de QA — Mapa de Decomposição

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — Mapa de Decomposição

### 📋 A. Objetivo da Tela
A página `Mapa de Decomposição` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
Ela responde a perguntas-chave de negócio, fornecendo visão gerencial e operacional sobre os dados.

### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)
- [ ] Módulo/Gráfico: **Evolução da Receita Líquida X Custos** (clusteredColumnChart)
- [ ] Módulo/Gráfico: **Evolução da Receita Líquida Ano Atual X Ano Anterior** (clusteredColumnChart)
- [ ] Módulo/Gráfico: **Evolução da Receita Líquida X Despesas Operacionais** (clusteredColumnChart)
- [ ] Módulo/Gráfico: **Evolução dos Custos Ano Atual X Ano Anterior** (clusteredColumnChart)
- [ ] Módulo/Gráfico: **Evolução da Receita Líquida X Resultado Operacional** (clusteredColumnChart)
- [ ] Módulo/Gráfico: **Evolução do Resultado Operacional Ano Atual X Ano Anterior** (clusteredColumnChart)

### 🔍 C. Segmentadores e Filtros Específicos
- [ ] Filtro: **Segmentador de Múltiplos** (Campo: `Múltiplos`)

### 📈 D. Regras de Negócio e Métricas Críticas
- [ ] Métrica: **CCustoLY_grafico** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **rresultado_operacionalLY** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **CCusto_grafico** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MReceita_Liquida** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **despesaope** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **rresultado_operacional** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MReceita_Liquida_LY** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **saldo_balancete_AM** — *Validar cálculo e exibição do valor.*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `balancetenew` ➔ ``bi-performance.BI_PROD.BALANCETENEW``
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `d_plano_dre` ➔ ``bi-performance.BI_PROD.D_PLANO_DRE``
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `d_mascara_DRE` ➔ ``bi-performance.BI_PROD.D_MASCARA_DRE``
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``