# Roteiro de Validação de QA — BLATRI

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — BLATRI

### 📋 A. Objetivo da Tela
A página `BLATRI` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
Ela responde a perguntas-chave de negócio, fornecendo visão gerencial e operacional sobre os dados.

### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)
- [ ] Módulo/Gráfico: **Disponível X Contas a Receber X Estoques** (clusteredColumnChart)
- [ ] Módulo/Gráfico: **Curto Prazo X Longo Prazo** (clusteredColumnChart)
- [ ] Módulo/Gráfico: **Imobilizado X Investimentos** (clusteredColumnChart)

### 🔍 C. Segmentadores e Filtros Específicos
- [ ] Filtro: **Segmentador de Múltiplos** (Campo: `Múltiplos`)

### 📈 D. Regras de Negócio e Métricas Críticas
- [ ] Métrica: **Intangivel_atvncircu** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **investimentosatvncircu** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **BL_ATCIR_caixasequicaixas** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **BL_ATCIR_total_ativo_n_circulante** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **caixasequicaixas** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Imobilizadoatvncircu** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Saldo_Trimestral_bn** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Ativo_Direito_Uso** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **ATCIR_Estoques** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **BL_ATCIR_total_ativo_circulante** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **contas receber** — *Validar cálculo e exibição do valor.*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `d_mascara_ativo_BL` ➔ ``bi-performance.BI_PROD.D_MASCARA_ATIVO_BL``
- [ ] Tabela: `balancetenew` ➔ ``bi-performance.BI_PROD.BALANCETENEW``
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``