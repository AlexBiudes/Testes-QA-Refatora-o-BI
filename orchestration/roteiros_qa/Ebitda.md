# Roteiro de ValidaÃ§Ã£o de QA â Ebitda

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparaÃ§Ã£o com o Power BI original.

---
## ð 1. CritÃ©rios Gerais de ValidaÃ§Ã£o (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os tÃ­tulos, rÃ³tulos (labels), tooltips, cabeÃ§alhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **CoerÃªncia de UX/UI:** Verificar o alinhamento dos elementos, espaÃ§amento, comportamento de botÃµes de navegaÃ§Ã£o globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluÃ§Ãµes de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## ð¯ 2. CritÃ©rios EspecÃ­ficos da PÃ¡gina â Ebitda

### ð A. Objetivo da Tela
A pÃ¡gina `Ebitda` tem como objetivo entregar anÃ¡lises sobre indicadores de negÃ³cio e monitoramento de performance.
Ela responde a perguntas-chave de negÃ³cio, fornecendo visÃ£o gerencial e operacional sobre os dados.

### ð B. Elementos e GrÃ¡ficos a Validar (Apenas visuais nomeados)
- [ ] MÃ³dulo/GrÃ¡fico: **PerÃ­odo Anterior** (kpi)
- [ ] MÃ³dulo/GrÃ¡fico: **PerÃ­odo Atual** (kpi)
- [ ] MÃ³dulo/GrÃ¡fico: **Acumulado PerÃ­odo Atual** (card)
- [ ] MÃ³dulo/GrÃ¡fico: **Acumulado PerÃ­odo Anterior** (card)

### ð C. Segmentadores e Filtros EspecÃ­ficos
- [ ] Filtro: **Segmentador de MÃºltiplos** (Campo: `MÃºltiplos`)

### ð D. Regras de NegÃ³cio e MÃ©tricas CrÃ­ticas
- [ ] MÃ©trica: **EEBITDA_actual_month** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **Ebitda_acu_anoAnterior** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **empresa_selecionada_ou_grupo** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **EEbitda_ACU_IF** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **Ebitda** â *Ebitda*
- [ ] MÃ©trica: **EEbitdaLM** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **periodo_anterior** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **Ebitda** â *EEBITDA_actual_month, MReceita_Liquida*
- [ ] MÃ©trica: **periodo_atual** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **Ano_Mes_Anterior** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **%EbitdaAcu** â *EEbitda_ACU, MReceita_Liquida_ACU*
- [ ] MÃ©trica: **EbitdaAcu_receiliq_acuAnoanterior** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*

### ðï¸ E. ValidaÃ§Ã£o de Dados (BigQuery)
- [ ] Tabela: `d_mascara_ebitda` â ``bi-performance.BI_PROD.D_MASCARA_EBITDA``
- [ ] Tabela: `dlogo_cliente` â ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `d_clientes_time` â ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `balancetenew` â ``bi-performance.BI_PROD.BALANCETENEW``
- [ ] Tabela: `Medidas_balancetenew` â ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `dCalendario` â ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `dcolaboradores` â ``bi-performance.BI_PROD.DCOLABORADORES``