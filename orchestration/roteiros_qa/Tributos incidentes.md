# Roteiro de Validação de QA — Tributos incidentes

Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.

---
## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)
- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.
- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.
- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.
- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.
---
## 🎯 2. Critérios Específicos da Página — Tributos incidentes

### 📋 A. Objetivo da Tela
A página `Tributos incidentes` tem como objetivo entregar análises sobre indicadores de negócio e monitoramento de performance.
Ela responde a perguntas-chave de negócio, fornecendo visão gerencial e operacional sobre os dados.

### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)
- [ ] Módulo/Gráfico: **Período Atual** (kpi)
- [ ] Módulo/Gráfico: **Período Anterior** (kpi)
- [ ] Módulo/Gráfico: **Acumulado Período Atual** (kpi)
- [ ] Módulo/Gráfico: **Acumulado Período Anterior** (card)

### 🔍 C. Segmentadores e Filtros Específicos
- [ ] Filtro: **Segmentador de Múltiplos** (Campo: `Múltiplos`)

### 📈 D. Regras de Negócio e Métricas Críticas
- [ ] Métrica: **TributosIncidentes** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **Ano_Mes_Anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **TributosIncidentes_acu_anoAnterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **TributosIncidentes** — *TributosIncidentes_acu_anoAnterior, MReceita_Bruta_Acumulada_LY*
- [ ] Métrica: **TributosIncidentesCofins** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **TributosIncidentesIPI** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **TributosIncidentes** — *TributosIncidentes, MReceita_bruta*
- [ ] Métrica: **TributosIncidentes** — *TributosIncidentes_ACU, MReceita_Bruta_ACU*
- [ ] Métrica: **TributosIncidentesCPRB** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **TributosIncidentesISS** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **TributosIncidentes** — *TributosIncidentes*
- [ ] Métrica: **TributosIncidentes_ACU** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **TributosIncidentesLM** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **TributosIncidentesIcms** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_atual** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **periodo_anterior** — *Validar cálculo e exibição do valor.*
- [ ] Métrica: **TributosIncidentesPIS** — *Validar cálculo e exibição do valor.*

### 🗄️ E. Validação de Dados (BigQuery)
- [ ] Tabela: `dcolaboradores` ➔ ``bi-performance.BI_PROD.DCOLABORADORES``
- [ ] Tabela: `d_clientes_time` ➔ ``bi-performance.BI_PROD.D_CLIENTES_TIME``
- [ ] Tabela: `Medidas_balancetenew` ➔ ``bi-performance.BI_PROD.MEDIDAS_BALANCETENEW``
- [ ] Tabela: `dlogo_cliente` ➔ ``bi-performance.BI_PROD.DLOGO_CLIENTE``
- [ ] Tabela: `dCalendario` ➔ ``bi-performance.BI_PROD.DCALENDARIO``