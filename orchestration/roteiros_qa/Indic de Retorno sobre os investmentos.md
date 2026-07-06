# Roteiro de ValidaÃ§Ã£o de QA â Indic de Retorno sobre os investmentos

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparaÃ§Ã£o com o Power BI original.

---
## ð 1. CritÃ©rios Gerais de ValidaÃ§Ã£o (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os tÃ­tulos, rÃ³tulos (labels), tooltips, cabeÃ§alhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **CoerÃªncia de UX/UI:** Verificar o alinhamento dos elementos, espaÃ§amento, comportamento de botÃµes de navegaÃ§Ã£o globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluÃ§Ãµes de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## ð¯ 2. CritÃ©rios EspecÃ­ficos da PÃ¡gina â Indic de Retorno sobre os investmentos

### ð A. Objetivo da Tela
A pÃ¡gina `Indic de Retorno sobre os investmentos` tem como objetivo entregar anÃ¡lises sobre indicadores de negÃ³cio e monitoramento de performance.
Ela responde a perguntas-chave de negÃ³cio, fornecendo visÃ£o gerencial e operacional sobre os dados.

### ð B. Elementos e GrÃ¡ficos a Validar (Apenas visuais nomeados)
- [ ] MÃ³dulo/GrÃ¡fico: **Investimento Total** (lineChart)
- [ ] MÃ³dulo/GrÃ¡fico: **EvoluÃ§Ã£o do Lucro LÃ­quido** (clusteredColumnChart)
- [ ] MÃ³dulo/GrÃ¡fico: **EvoluÃ§Ã£o dos Ativos** (clusteredColumnChart)
- [ ] MÃ³dulo/GrÃ¡fico: **Retorno Sobre o PL** (lineChart)
- [ ] MÃ³dulo/GrÃ¡fico: **EvoluÃ§Ã£o do PatrimÃ´nio LÃ­quido** (clusteredColumnChart)

### ð C. Segmentadores e Filtros EspecÃ­ficos
- [ ] Filtro: **Segmentador de MÃºltiplos** (Campo: `MÃºltiplos`)

### ð D. Regras de NegÃ³cio e MÃ©tricas CrÃ­ticas
- [ ] MÃ©trica: **PPatrimonio Liquido_retorno_invest** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **patrimonioLiq** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **Ano_Mes_Anterior** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **periodo_anterior** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **Investimentototal_ACU** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **InvestimentoACUanoAnterior** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **IInvestimento TotalLM** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **PatrimonioLiquidoAcumuladoAnoAnterior** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **LLucro_liquido_actual_month** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **PPatrimonio Liquido_LM** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **totativo** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **periodo_atual** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **IInvestimento Total** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **PPatrimonio_Liquido_ACU** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **ppatrimonio_roi_actual_month** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*

### ðï¸ E. ValidaÃ§Ã£o de Dados (BigQuery)
- [ ] Tabela: `dlogo_cliente` â ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `d_clientes_time` â ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `dCalendario` â ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `F_analise_especialistas` â ``bi-performance.BI_PROD.F_ANALISE_ESPECIALISTAS``
- [ ] Tabela: `dcolaboradores` â ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `Medidas_balancetenew` â ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``