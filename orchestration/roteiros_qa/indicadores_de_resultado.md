# Roteiro de ValidaÃ§Ã£o de QA â indicadores_de_resultado

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparaÃ§Ã£o com o Power BI original.

---
## ð 1. CritÃ©rios Gerais de ValidaÃ§Ã£o (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os tÃ­tulos, rÃ³tulos (labels), tooltips, cabeÃ§alhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **CoerÃªncia de UX/UI:** Verificar o alinhamento dos elementos, espaÃ§amento, comportamento de botÃµes de navegaÃ§Ã£o globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluÃ§Ãµes de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## ð¯ 2. CritÃ©rios EspecÃ­ficos da PÃ¡gina â indicadores_de_resultado

### ð A. Objetivo da Tela
A pÃ¡gina `indicadores_de_resultado` tem como objetivo entregar anÃ¡lises sobre indicadores de negÃ³cio e monitoramento de performance.
Ela responde a perguntas-chave de negÃ³cio, fornecendo visÃ£o gerencial e operacional sobre os dados.

### ð B. Elementos e GrÃ¡ficos a Validar (Apenas visuais nomeados)
- [ ] MÃ³dulo/GrÃ¡fico: **PerÃ­odo Atual** (kpi)
- [ ] MÃ³dulo/GrÃ¡fico: **PerÃ­odo Anterior** (kpi)
- [ ] MÃ³dulo/GrÃ¡fico: **Acumulado PerÃ­odo Atual** (card)
- [ ] MÃ³dulo/GrÃ¡fico: **Acumulado PerÃ­odo Anterior** (card)

### ð C. Segmentadores e Filtros EspecÃ­ficos
- [ ] Filtro: **Segmentador de MÃºltiplos** (Campo: `MÃºltiplos`)

### ð D. Regras de NegÃ³cio e MÃ©tricas CrÃ­ticas
- [ ] MÃ©trica: **MReceita_Liquida_Acumulada_LY** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **LLucro_liquido_acu_LY** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **LLucro_liquidoLM** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **%liq** â *MReceita_Liquida_ACU, MReceita_Bruta_ACU*
- [ ] MÃ©trica: **MesMaisAntigo** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **MargemBruta** â *MargemBru*
- [ ] MÃ©trica: **Resultado_Operacional_ACU_ReceitaLiquida_ACU** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **%liq** â *MReceita_Liquida_Acumulada_LY, MReceita_Bruta_Acumulada_LY*
- [ ] MÃ©trica: **MMargem_Bruta_ACU** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **liq** â *MReceita_Liquida, MReceita_bruta*
- [ ] MÃ©trica: **LLucro_liquido** â *LLucro_liquido_actual_month, MReceita_Liquida*
- [ ] MÃ©trica: **%Resultado_Op_ACU** â *rresultado_operacional_ACU_LY, MReceita_Liquida_Acumulada_LY*
- [ ] MÃ©trica: **%MargemB_acu_LY** â *MMargem_Bruta_acu_LY, MReceita_Liquida_Acumulada_LY*
- [ ] MÃ©trica: **LLucro_liquido_Acu_ReceitaLiq_Acu** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **empresa_selecionada_ou_grupo** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **Resultado_Operacional** â *rresultado_operacional, MReceita_Liquida*
- [ ] MÃ©trica: **LLucro_liquido_actual_month** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **MMargem_Bruta_acu_LY** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **MReceita_Liquida_ACU** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **LLucro_liquido_ACU** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **rresultado_operacionalLM** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **MReceita_Liquida** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **%LLucro_liquido** â *LLucro_liquido*
- [ ] MÃ©trica: **MReceita_Liquida_LM** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **periodo_atual** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **MMargem_bruta_actual_month** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **liq** â *liq*
- [ ] MÃ©trica: **MMargem_brutaLM** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **periodo_anterior** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **MargemBru** â *MMargem_bruta_actual_month, MReceita_Liquida*
- [ ] MÃ©trica: **%LLucro_liquido_Acu** â *LLucro_liquido_acu_LY, MReceita_Liquida_Acumulada_LY*
- [ ] MÃ©trica: **rresultado_operacional_ACU_LY** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **%margemBruAcu** â *MMargem_Bruta_ACU, MReceita_Liquida_ACU*
- [ ] MÃ©trica: **Ano_Mes_Anterior** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **Resultado_Operacional** â *Resultado_Operacional*
- [ ] MÃ©trica: **rresultado_operacional_ACU** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*
- [ ] MÃ©trica: **rresultado_operacional** â *Validar cÃ¡lculo e exibiÃ§Ã£o do valor.*

### ðï¸ E. ValidaÃ§Ã£o de Dados (BigQuery)
- [ ] Tabela: `d_clientes_time` â ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `Medidas_balancetenew` â ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `dlogo_cliente` â ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `dcolaboradores` â ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `dCalendario` â ``bi-performance.BI_PROD.DCALENDARIO``