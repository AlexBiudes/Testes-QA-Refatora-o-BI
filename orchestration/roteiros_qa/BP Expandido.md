# Roteiro de ValidaÃ§Ã£o de QA â BP Expandido

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparaÃ§Ã£o com o Power BI original.

---
## ð 1. CritÃ©rios Gerais de ValidaÃ§Ã£o (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os tÃ­tulos, rÃ³tulos (labels), tooltips, cabeÃ§alhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **CoerÃªncia de UX/UI:** Verificar o alinhamento dos elementos, espaÃ§amento, comportamento de botÃµes de navegaÃ§Ã£o globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluÃ§Ãµes de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## ð¯ 2. CritÃ©rios EspecÃ­ficos da PÃ¡gina â BP Expandido

### ð A. Objetivo da Tela
A pÃ¡gina `BP Expandido` tem como objetivo entregar anÃ¡lises sobre indicadores de negÃ³cio e monitoramento de performance.
Ela responde a perguntas-chave de negÃ³cio, fornecendo visÃ£o gerencial e operacional sobre os dados.

### ð B. Elementos e GrÃ¡ficos a Validar (Apenas visuais nomeados)
- [ ] MÃ³dulo/GrÃ¡fico: **Fundo_menu** (shape)
- [ ] MÃ³dulo/GrÃ¡fico: **DisponÃ­vel X Contas a Receber X Estoques** (clusteredColumnChart)
- [ ] MÃ³dulo/GrÃ¡fico: **voltar_BP_clean** (actionButton)
- [ ] MÃ³dulo/GrÃ¡fico: **Seletor_meses** (slicer)
- [ ] MÃ³dulo/GrÃ¡fico: **company_intercompany** (slicer)
- [ ] MÃ³dulo/GrÃ¡fico: **Curto Prazo X Longo Prazo** (clusteredColumnChart)
- [ ] MÃ³dulo/GrÃ¡fico: **Contas_ativos** (slicer)
- [ ] MÃ³dulo/GrÃ¡fico: **Contas_Passivos** (slicer)
- [ ] MÃ³dulo/GrÃ¡fico: **Imobilizado X Investimentos** (clusteredColumnChart)

### ð C. Segmentadores e Filtros EspecÃ­ficos
- [ ] Filtro: **Segmentador de MÃºltiplos** (Campo: `MÃºltiplos`)

### ð D. Regras de NegÃ³cio e MÃ©tricas CrÃ­ticas
- [ ] MÃ©trica: **BL_ATCIR_total_ativo_n_circulante** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **BL_ATCIR_total_ativo_circulante** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **Ativo_Direito_Uso** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **contas receber** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **Imobilizadoatvncircu** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **caixasequicaixas** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **investimentosatvncircu** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **Intangivel_atvncircu** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **BL_ATCIR_caixasequicaixas** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **saldo_passivo_balancetenew** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **ATCIR_Estoques** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **total_mes_atual** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*

### ðï¸ E. ValidaÃ§Ã£o de Dados (BigQuery)
- [ ] Tabela: `d_clientes_time` â ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `dCalendario` â ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `d_mascara_passivo_pl_teste` â ``bi-performance.BI_PROD.D_MASCARA_PASSIVO_PL_TESTE``
- [ ] Tabela: `Medidas_balancetenew` â ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `dlogo_cliente` â ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `d_mascara_ativo_BL` â ``bi-performance.BI_PROD.D_MASCARA_ATIVO_BL``
- [ ] Tabela: `dcolaboradores` â ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `balancetenew` â ``bi-performance.BI_PROD.BALANCETENEW``
- [ ] Tabela: `d_Plano_Depara` â ``bi-performance.BI_PROD.D_PLANO_DEPARA``