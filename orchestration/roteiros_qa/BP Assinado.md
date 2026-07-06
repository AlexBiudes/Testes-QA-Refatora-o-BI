# Roteiro de Validação de QA — BP Assinado

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — BP Assinado

### 📋 A. Objetivo da Tela
A página `BP Assinado` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
Ela responde a perguntas-chave de negócio, fornecendo visão gerencial e operacional sobre os dados.

### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)
- [ ] Módulo/Gráfico: **Fundo_menu** (shape)
- [ ] Módulo/Gráfico: **Disponível X Contas a Receber X Estoques** (clusteredColumnChart)
- [ ] Módulo/Gráfico: **voltar_BP_clean** (actionButton)
- [ ] Módulo/Gráfico: **Seletor_meses** (slicer)
- [ ] Módulo/Gráfico: **company_intercompany** (slicer)
- [ ] Módulo/Gráfico: **Curto Prazo X Longo Prazo** (clusteredColumnChart)
- [ ] Módulo/Gráfico: **Contas_ativos** (slicer)
- [ ] Módulo/Gráfico: **Contas_Passivos** (slicer)
- [ ] Módulo/Gráfico: **Imobilizado X Investimentos** (clusteredColumnChart)

### 🔍 C. Segmentadores e Filtros Específicos
- [ ] Filtro: **Segmentador de Múltiplos** (Campo: `Múltiplos`)

### 📈 D. Regras de Negócio e Métricas Críticas
- [ ] Métrica: **variacao_saldo_passivo%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **caixasequicaixas** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_num_mes_ano_LY** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **saldo_passivo_balancetenew** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **variacao_valor_balancetenew%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Intangivel_atvncircu** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_data_completo** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_num_mes_ano** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **saLdo_passivo_balancetenew_df_ass** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Imobilizadoatvncircu** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Ativo_Direito_Uso** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **BL_ATCIR_total_ativo_circulante** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **ATCIR_Estoques** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **contas receber** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **BL_ATCIR_caixasequicaixas** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **BL_ATCIR_total_ativo_n_circulante** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **valor_balancetenew_BP** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **valor_balancetenew_BP_LY** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **saldo_passivo_balancetenew_LY** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **investimentosatvncircu** — *Validar cálculo e exibição do valor.*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `balancetenew` ➔ ``bi-performance.BI_PROD.BALANCETENEW``
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `d_mascara_passivo_pl_teste` ➔ ``bi-performance.BI_PROD.D_MASCARA_PASSIVO_PL_TESTE``
- [ ] Tabela: `d_Plano_Depara` ➔ ``bi-performance.BI_PROD.D_PLANO_DEPARA``
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `d_mascara_ativo_BL` ➔ ``bi-performance.BI_PROD.D_MASCARA_ATIVO_BL``
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``