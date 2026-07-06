# Roteiro de ValidaÃ§Ã£o de QA â AnÃ¡lise de SolvÃªncia do NegÃ³cio

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparaÃ§Ã£o com o Power BI original.

---
## ð 1. CritÃ©rios Gerais de ValidaÃ§Ã£o (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os tÃ­tulos, rÃ³tulos (labels), tooltips, cabeÃ§alhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **CoerÃªncia de UX/UI:** Verificar o alinhamento dos elementos, espaÃ§amento, comportamento de botÃµes de navegaÃ§Ã£o globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluÃ§Ãµes de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## ð¯ 2. CritÃ©rios EspecÃ­ficos da PÃ¡gina â AnÃ¡lise de SolvÃªncia do NegÃ³cio

### ð A. Objetivo da Tela
A pÃ¡gina `AnÃ¡lise de SolvÃªncia do NegÃ³cio` tem como objetivo entregar anÃ¡lises sobre indicadores de negÃ³cio e monitoramento de performance.
Ela responde a perguntas-chave de negÃ³cio, fornecendo visÃ£o gerencial e operacional sobre os dados.

### ð B. Elementos e GrÃ¡ficos a Validar (Apenas visuais nomeados)
- [ ] Validar a presenÃ§a de todos os mÃ³dulos e tabelas da tela.

### ð C. Segmentadores e Filtros EspecÃ­ficos
- [ ] Filtro: **Segmentador de MÃºltiplos** (Campo: `MÃºltiplos`)

### ð D. Regras de NegÃ³cio e MÃ©tricas CrÃ­ticas
- [ ] MÃ©trica: **solvencia** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **solvenciaMemoriaCalculoHTML** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*

### ðï¸ E. ValidaÃ§Ã£o de Dados (BigQuery)
- [ ] Tabela: `dcolaboradores` â ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `Medidas_balancetenew` â ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `dCalendario` â ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `dlogo_cliente` â ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `d_clientes_time` â ``bi-performance.BI_PROD.D_CLIENTES_TIME``