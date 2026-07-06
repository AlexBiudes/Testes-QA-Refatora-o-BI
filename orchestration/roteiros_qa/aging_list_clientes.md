# Roteiro de ValidaÃ§Ã£o de QA â aging_list_clientes

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparaÃ§Ã£o com o Power BI original.

---
## ð 1. CritÃ©rios Gerais de ValidaÃ§Ã£o (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os tÃ­tulos, rÃ³tulos (labels), tooltips, cabeÃ§alhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **CoerÃªncia de UX/UI:** Verificar o alinhamento dos elementos, espaÃ§amento, comportamento de botÃµes de navegaÃ§Ã£o globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluÃ§Ãµes de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## ð¯ 2. CritÃ©rios EspecÃ­ficos da PÃ¡gina â aging_list_clientes

### ð A. Objetivo da Tela
A pÃ¡gina `aging_list_clientes` tem como objetivo entregar anÃ¡lises sobre indicadores de negÃ³cio e monitoramento de performance.
Ela responde a perguntas-chave de negÃ³cio, fornecendo visÃ£o gerencial e operacional sobre os dados.

### ð B. Elementos e GrÃ¡ficos a Validar (Apenas visuais nomeados)
- [ ] Validar a presenÃ§a de todos os mÃ³dulos e tabelas da tela.

### ð C. Segmentadores e Filtros EspecÃ­ficos
- [ ] Filtro: **Segmentador de MÃºltiplos** (Campo: `MÃºltiplos`)

### ð D. Regras de NegÃ³cio e MÃ©tricas CrÃ­ticas
- [ ] MÃ©trica: **MesMaisAntigo** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*

### ðï¸ E. ValidaÃ§Ã£o de Dados (BigQuery)
- [ ] Tabela: `F_analise_especialistas` â ``bi-performance.BI_PROD.F_ANALISE_ESPECIALISTAS``
- [ ] Tabela: `balancetenew` â ``bi-performance.BI_PROD.BALANCETENEW``
- [ ] Tabela: `Medidas_balancetenew` â ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `d_aging List_dbase` â ``bi-performance.BI_PROD.D_AGING LIST_DBASE``
- [ ] Tabela: `dlogo_cliente` â ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `d_origem_operacao_aging` â ``bi-performance.BI_PROD.D_ORIGEM_OPERACAO_AGING``
- [ ] Tabela: `d_clientes_time` â ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `dcolaboradores` â ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `F_Aging_List_Contas_Receber` â ``bi-performance.BI_PROD.F_AGING_LIST_CONTAS_RECEBER``
- [ ] Tabela: `dCalendario` â ``bi-performance.BI_PROD.DCALENDARIO``