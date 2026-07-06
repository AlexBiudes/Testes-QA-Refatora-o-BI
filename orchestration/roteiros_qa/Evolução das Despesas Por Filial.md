# Roteiro de Validação de QA — Evolução das Despesas Por Filial

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — Evolução das Despesas Por Filial

### 📋 A. Objetivo da Tela
A página `Evolução das Despesas Por Filial` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
Ela responde a perguntas-chave de negócio, fornecendo visão gerencial e operacional sobre os dados.

### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)
- [ ] Validar a presença de todos os módulos e tabelas da tela.

### 🔍 C. Segmentadores e Filtros Específicos
- [ ] Filtro: **Segmentador de Múltiplos** (Campo: `Múltiplos`)

### 📈 D. Regras de Negócio e Métricas Críticas
- [ ] Métrica: **desvio%** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **desvio** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesa_adm_acu** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaADM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MesMaisAntigo** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesa_outras_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesa_comercial** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesa_com_pessoal_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_atual** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **DDespesaPessoal** — *Validar cálculo e exibição do valor.*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `d_plano_dre` ➔ ``bi-performance.BI_PROD.D_PLANO_DRE``
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `balancetenew` ➔ ``bi-performance.BI_PROD.BALANCETENEW``
- [ ] Tabela: `d_mascara_DRE` ➔ ``bi-performance.BI_PROD.D_MASCARA_DRE``
- [ ] Tabela: `d_despesas_clientes` ➔ ``bi-performance.BI_PROD.D_DESPESAS_CLIENTES``
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``