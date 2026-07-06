# Roteiro de ValidaÃ§Ã£o de QA â TendÃªncias Ebitda

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparaÃ§Ã£o com o Power BI original.

---
## ð 1. CritÃ©rios Gerais de ValidaÃ§Ã£o (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os tÃ­tulos, rÃ³tulos (labels), tooltips, cabeÃ§alhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **CoerÃªncia de UX/UI:** Verificar o alinhamento dos elementos, espaÃ§amento, comportamento de botÃµes de navegaÃ§Ã£o globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluÃ§Ãµes de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## ð¯ 2. CritÃ©rios EspecÃ­ficos da PÃ¡gina â TendÃªncias Ebitda

### ð A. Objetivo da Tela
A pÃ¡gina `TendÃªncias Ebitda` tem como objetivo entregar anÃ¡lises sobre indicadores de negÃ³cio e monitoramento de performance.
Ela responde a perguntas-chave de negÃ³cio, fornecendo visÃ£o gerencial e operacional sobre os dados.

### ð B. Elementos e GrÃ¡ficos a Validar (Apenas visuais nomeados)
- [ ] MÃ³dulo/GrÃ¡fico: **% do EBITDA sobre a Receita LÃ­quida** (clusteredColumnChart)

### ð C. Segmentadores e Filtros EspecÃ­ficos
- [ ] Filtro: **Segmentador de MÃºltiplos** (Campo: `MÃºltiplos`)

### ð D. Regras de NegÃ³cio e MÃ©tricas CrÃ­ticas
- [ ] MÃ©trica: **MMargem_bruta** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **Endividamento total** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **empresa_selecionada_ou_grupo** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **EEbitda** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **FFaturamento** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **Ebitda** â *EEBITDA_actual_month, MReceita_Liquida*

### ðï¸ E. ValidaÃ§Ã£o de Dados (BigQuery)
- [ ] Tabela: `dcolaboradores` â ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `dlogo_cliente` â ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `dCalendario` â ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `Medidas_balancetenew` â ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `d_clientes_time` â ``bi-performance.BI_PROD.D_CLIENTES_TIME``