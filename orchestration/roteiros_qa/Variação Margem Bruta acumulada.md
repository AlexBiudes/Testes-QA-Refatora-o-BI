# Roteiro de Validação de QA — Variação Margem Bruta acumulada

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — Variação Margem Bruta acumulada

### 📋 A. Objetivo da Tela
A página `Variação Margem Bruta acumulada` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
Ela responde a perguntas-chave de negócio, fornecendo visão gerencial e operacional sobre os dados.

### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)
- [ ] Módulo/Gráfico: **menu** (image)
- [ ] Módulo/Gráfico: **fundo_menu** (shape)
- [ ] Módulo/Gráfico: **menu_despesas** (image)
- [ ] Módulo/Gráfico: **botão_menu** (image)
- [ ] Módulo/Gráfico: **Período Atual** (kpi)
- [ ] Módulo/Gráfico: **Período Anterior** (kpi)
- [ ] Módulo/Gráfico: **Acumulado Período Atual** (kpi)
- [ ] Módulo/Gráfico: **Acumulado Período Anterior** (card)

### 🔍 C. Segmentadores e Filtros Específicos
- [ ] Filtro: **Segmentador de Múltiplos** (Campo: `Múltiplos`)

### 📈 D. Regras de Negócio e Métricas Críticas
- [ ] Métrica: **MMargem_Bruta_acu_LY** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%MMargemBrutaAcum** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MargemBruta** — *MargemBru*
- [ ] Métrica: **%LLucroLiquidovsanterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MMargem_Bruta_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MMargem_brutaLM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_atual** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%MargemB_acu_LY** — *MMargem_Bruta_acu_LY, MReceita_Liquida_Acumulada_LY*
- [ ] Métrica: **%margemBruAcu** — *MMargem_Bruta_ACU, MReceita_Liquida_ACU*
- [ ] Métrica: **MesMaisAntigo** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Ano_Mes_Anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%DDespesaADMvsanterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MargemBru** — *MMargem_bruta_actual_month, MReceita_Liquida*
- [ ] Métrica: **empresa_selecionada_ou_grupo** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **%DespesaPessoalvsanterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **MMargem_bruta_actual_month** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_anterior** — *Validar cálculo e exibição do valor.*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `balancetenew` ➔ ``bi-performance.BI_PROD.BALANCETENEW``
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``