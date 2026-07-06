# Roteiro de ValidaÃ§Ã£o de QA â DRE Assinado

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparaÃ§Ã£o com o Power BI original.

---
## ð 1. CritÃ©rios Gerais de ValidaÃ§Ã£o (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os tÃ­tulos, rÃ³tulos (labels), tooltips, cabeÃ§alhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **CoerÃªncia de UX/UI:** Verificar o alinhamento dos elementos, espaÃ§amento, comportamento de botÃµes de navegaÃ§Ã£o globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluÃ§Ãµes de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## ð¯ 2. CritÃ©rios EspecÃ­ficos da PÃ¡gina â DRE Assinado

### ð A. Objetivo da Tela
A pÃ¡gina `DRE Assinado` tem como objetivo entregar anÃ¡lises sobre indicadores de negÃ³cio e monitoramento de performance.
Ela responde a perguntas-chave de negÃ³cio, fornecendo visÃ£o gerencial e operacional sobre os dados.

### ð B. Elementos e GrÃ¡ficos a Validar (Apenas visuais nomeados)
- [ ] MÃ³dulo/GrÃ¡fico: **EvoluÃ§Ã£o da Receita LÃ­quida X Custos** (clusteredColumnChart)
- [ ] MÃ³dulo/GrÃ¡fico: **EvoluÃ§Ã£o da Receita LÃ­quida Ano Atual X Ano Anterior** (clusteredColumnChart)
- [ ] MÃ³dulo/GrÃ¡fico: **EvoluÃ§Ã£o da Receita LÃ­quida X Despesas Operacionais** (clusteredColumnChart)
- [ ] MÃ³dulo/GrÃ¡fico: **EvoluÃ§Ã£o dos Custos Ano Atual X Ano Anterior** (clusteredColumnChart)
- [ ] MÃ³dulo/GrÃ¡fico: **EvoluÃ§Ã£o da Receita LÃ­quida X Resultado Operacional** (clusteredColumnChart)
- [ ] MÃ³dulo/GrÃ¡fico: **EvoluÃ§Ã£o do Resultado Operacional Ano Atual X Ano Anterior** (clusteredColumnChart)

### ð C. Segmentadores e Filtros EspecÃ­ficos
- [ ] Filtro: **Segmentador de MÃºltiplos** (Campo: `MÃºltiplos`)

### ð D. Regras de NegÃ³cio e MÃ©tricas CrÃ­ticas
- [ ] MÃ©trica: **variacao_valor_balancete_DRE_AH** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **periodo_num_mes_ano_LY** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **periodo_num_mes_ano** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **rresultado_operacionalLY** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **despesaope** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **CCusto_grafico** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **variacao_valor_balancetenew%** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **valor_balancetenew_DRE_LY** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **MReceita_Liquida_LY** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **rresultado_operacional** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **valor_balancetenew_DRE** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **MReceita_Liquida** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **CCustoLY_grafico** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **resultado_DRE** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **periodo_data_completo** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*

### ðï¸ E. ValidaÃ§Ã£o de Dados (BigQuery)
- [ ] Tabela: `d_clientes_time` â ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `Medidas_balancetenew` â ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `balancetenew` â ``bi-performance.BI_PROD.BALANCETENEW``
- [ ] Tabela: `d_plano_dre` â ``bi-performance.BI_PROD.D_PLANO_DRE``
- [ ] Tabela: `dlogo_cliente` â ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `dcolaboradores` â ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `dCalendario` â ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `d_mascara_DRE` â ``bi-performance.BI_PROD.D_MASCARA_DRE``