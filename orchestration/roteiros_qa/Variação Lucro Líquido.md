# Roteiro de Validação de QA — Variação Lucro Líquido

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — Variação Lucro Líquido

### 📋 A. Objetivo da Tela
A página `Variação Lucro Líquido` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
Ela responde a perguntas-chave de negócio, fornecendo visão gerencial e operacional sobre os dados.

### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)
- [ ] Módulo/Gráfico: **Período Anterior** (kpi)
- [ ] Módulo/Gráfico: **Acumulado Período Anterior** (card)
- [ ] Módulo/Gráfico: **Período Atual** (kpi)
- [ ] Módulo/Gráfico: **Acumulado Período Atual** (kpi)

### 🔍 C. Segmentadores e Filtros Específicos
- [ ] Filtro: **Segmentador de Múltiplos** (Campo: `Múltiplos`)

### 📈 D. Regras de Negócio e Métricas Críticas
- [ ] Métrica: **MMargem_bruta** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **LLucro_Liquido** — *LLucro_liquido_actual_month, MReceita_Liquida_actual_month*
- [ ] Métrica: **resultado_financeiro** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_atual** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%LLucro_liquido** — *LLucro_liquido*
- [ ] Métrica: **periodo_anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%LLucro_liquido_Acu** — *LLucro_liquido_acu_LY, MReceita_Liquida_Acumulada_LY*
- [ ] Métrica: **rresultado_operacional** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **LLucro_liquido** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **LLucro_liquido_acu_LY** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Lucro_liquido_LY** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **LLucro_liquido_actual_month** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **LLucro_liquido_Acu_ReceitaLiq_Acu** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MesMaisAntigo** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **LLucro_liquido_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Ano_Mes_Anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **LLucro_liquidoLM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **TributosIncidentes_grafico** — *Validar cálculo e exibição do valor.*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `Resultado Financeiro` ➔ ``bi-performance.BI_PROD.RESULTADO FINANCEIRO``
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``