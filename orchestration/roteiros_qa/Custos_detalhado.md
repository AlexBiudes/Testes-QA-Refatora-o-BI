# Roteiro de Validação de QA — Custos_detalhado

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — Custos_detalhado

### 📋 A. Objetivo da Tela
A página `Custos_detalhado` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
Ela responde a perguntas-chave de negócio, fornecendo visão gerencial e operacional sobre os dados.

### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)
- [ ] Módulo/Gráfico: **botao_análise_margem_ACU** (image)
- [ ] Módulo/Gráfico: **bota_margem** (image)
- [ ] Módulo/Gráfico: **Tabela_produto** (tableEx)
- [ ] Módulo/Gráfico: **Tabela_saldo_grupo** (tableEx)
- [ ] Módulo/Gráfico: **Vendas Mês a Mês** (clusteredColumnChart)
- [ ] Módulo/Gráfico: **Variação das Contas Patrimoniais** (waterfallChart)
- [ ] Módulo/Gráfico: **Variação das Vendas  Vs. Variação dos Custos** (clusteredColumnChart)
- [ ] Módulo/Gráfico: **Fluxo dos Financiamentos** (waterfallChart)
- [ ] Módulo/Gráfico: **Circulo_cinza_direito** (shape)
- [ ] Módulo/Gráfico: **grupo_roxo** (shape)
- [ ] Módulo/Gráfico: **grupo _branco** (shape)
- [ ] Módulo/Gráfico: **Seletor_meses** (slicer)
- [ ] Módulo/Gráfico: **produto_branco** (shape)
- [ ] Módulo/Gráfico: **produto_roxo** (shape)
- [ ] Módulo/Gráfico: **Custos Totais Mês Anterior** (card)
- [ ] Módulo/Gráfico: **Custos  Totais Acumulado** (card)
- [ ] Módulo/Gráfico: **Custos Totais** (card)
- [ ] Módulo/Gráfico: **Tabela_produto_variacao** (tableEx)
- [ ] Módulo/Gráfico: **Contas_Passivos** (slicer)
- [ ] Módulo/Gráfico: **variação_custos** (card)
- [ ] Módulo/Gráfico: **Custos Mês a Mês** (clusteredColumnChart)
- [ ] Módulo/Gráfico: **Margem Bruta % Mês a Mês** (clusteredColumnChart)
- [ ] Módulo/Gráfico: **Fluxo dos Investimentos** (waterfallChart)
- [ ] Módulo/Gráfico: **Variação Líquida do Caixa** (waterfallChart)
- [ ] Módulo/Gráfico: **botao_visao_geral** (image)
- [ ] Módulo/Gráfico: **botao_tendenc** (image)
- [ ] Módulo/Gráfico: **linha verde** (shape)
- [ ] Módulo/Gráfico: **quadrado fundo** (shape)
- [ ] Módulo/Gráfico: **Custos VS Margem** (lineClusteredColumnComboChart)
- [ ] Módulo/Gráfico: **Margem Bruta $ Mês a Mês** (clusteredColumnChart)
- [ ] Módulo/Gráfico: **Variação da Margem em %** (clusteredColumnChart)
- [ ] Módulo/Gráfico: **filtro_grupo** (slicer)

### 🔍 C. Segmentadores e Filtros Específicos
- [ ] Filtro: **Segmentador de Múltiplos** (Campo: `Múltiplos`)

### 📈 D. Regras de Negócio e Métricas Críticas
- [ ] Métrica: **variacao%_margem** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **custo_medio_por_grupo_produto** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao%_vendas** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%custo_sobre_receita_bruta_LM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao$_custo_medio_grupo_prod_Actual_Month** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **custo_medio_por_grupo_produto_LM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%custo_sobre_receita_bruta** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **custo_mes_atual** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **empresa_selecionada_ou_grupo** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%custos** — *custo_medio_por_produto_actual_month, venda_media_por_produto_actual_month*
- [ ] Métrica: **venda_media_por_produto_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **custo_por_produto** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **venda_media_por_produto_actual_month** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Ano_Mes_Anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **custo_mes_anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **custo_acumulado** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Vendas_Mes_Atual** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao%_custo_medio_grupo_prod_Actual_Month** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **margem_bruta$** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **custo_medio_por_grupo_produto_actual_month** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **quantidade_venda** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%custo_sobre_receita_bruta_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_atual** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao%_custo_medio_prduto_actual_Month** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **margem_bruta%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao%_custos** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **custo_medio_por_produto_actual_month** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%margem_lucro_por_produto** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **custo_medio_por_produto_LM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao$_custo_medio_prduto_actual_Month** — *Validar cálculo e exibição do valor.*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `balancetenew` ➔ ``bi-performance.BI_PROD.BALANCETENEW``
- [ ] Tabela: `Relatorio_Custos` ➔ ``bi-performance.BI_PROD.RELATORIO_CUSTOS``
- [ ] Tabela: `d_mascara_dfc` ➔ ``bi-performance.BI_PROD.D_MASCARA_DFC``
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `medidas__relatorio_custos` ➔ ``bi-performance.BI_PROD.MEDIDAS__RELATORIO_CUSTOS``
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `d_Plano_Depara` ➔ ``bi-performance.BI_PROD.D_PLANO_DEPARA``
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `d_grupo_de_produtos_custos` ➔ ``bi-performance.BI_PROD.D_GRUPO_DE_PRODUTOS_CUSTOS``
- [ ] Tabela: `d_produtos_custos` ➔ ``bi-performance.BI_PROD.D_PRODUTOS_CUSTOS``