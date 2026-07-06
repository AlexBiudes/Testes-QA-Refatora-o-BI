# Rastreamento de Status de Homologação QA

Este painel serve para rastrear o progresso dos testes de QA de cada tela da plataforma web. As telas devem ser testadas seguindo a ordem de priorização definida com a equipe.

## Legenda de Status
*   `⭕ Pendente` — Roteiro de testes gerado, aguardando início da homologação.
*   `🟡 Em Teste` — Validação visual ou de dados em andamento.
*   `🟢 Homologada` — Aprovada em todos os critérios de aceitação.
*   `🔴 Impedida/Erro` — Erro de dados, ortografia ou layout crítico encontrado.

---

## Painel de Homologação

| Página (Mãe / Subpágina) | Status | Responsável | Data Execução | Evidências / Observações |
| :--- | :---: | :---: | :---: | :--- |
| **Bloco DFC** | | | | |
| ├── DFC (Mãe) | 🔴 Impedida/Erro | Antigravity | 2026-07-03 | Impedida. Telas de DFC ausentes no compilado de frontend da Vercel (cards e roteador React não integrados). |
| ├── DFC ASSINADA | 🔴 Impedida/Erro | Antigravity | 2026-07-03 | Impedida. Tela ausente no compilado de frontend da Vercel. |
| ├── DFC_TRI | 🔴 Impedida/Erro | Antigravity | 2026-07-03 | Impedida. Tela ausente no compilado de frontend da Vercel. |
| ├── DFC EXPANDIDA | 🔴 Impedida/Erro | Antigravity | 2026-07-03 | Impedida. Tela ausente no compilado de frontend da Vercel. |
| ├── DFC EXP TRI | 🔴 Impedida/Erro | Antigravity | 2026-07-03 | Impedida. Tela ausente no compilado de frontend da Vercel. |
| └── Análise DFC | 🔴 Impedida/Erro | Antigravity | 2026-07-03 | Impedida. Tela ausente no compilado de frontend da Vercel. |
| | | | | |
| **Bloco Rentabilidade** | | | | |
| ├── Rentabilidade (Mãe) | 🔴 Impedida/Erro | Antigravity | 2026-07-03 | Impedida. Telas de Rentabilidade ausentes no compilado de frontend da Vercel. |
| ├── Indices de Rentabilidade | 🔴 Impedida/Erro | Antigravity | 2026-07-03 | Impedida. Tela ausente no compilado de frontend da Vercel. |
| ├── Indicadores de Rentabilidade Simulado | 🔴 Impedida/Erro | Antigravity | 2026-07-03 | Impedida. Tela ausente no compilado de frontend da Vercel. |
| └── Indicadores de Rentabilidade Simulado ACU | 🔴 Impedida/Erro | Antigravity | 2026-07-03 | Impedida. Tela ausente no compilado de frontend da Vercel. |
| | | | | |
| **Bloco DRE** | | | | |
| ├── DRE (Mãe) | 🔴 Impedida/Erro | Antigravity | 2026-06-26 | Bugs de soma visual nas linhas pai ('Despesas Gerais', 'Resultado Financeiro') reportados ao Diego. |
| ├── DRE Assinado | `🟡 Em Teste` | Antigravity | 2026-06-26 | Estrutura vertical e saldos mensais (Jan-Mai) validados no BQ, aguardando correção estrutural da DRE Mãe. |
| ├── DRE_expand | `🟢 Homologada` | Antigravity | 2026-06-26 | Variação mensal e evolução 2026 vs 2025 validadas no BQ (Receita, Custos, Despesas e Margem). |
| ├── TESTES_DRE | `🟢 Homologada` | Antigravity | 2026-06-26 | EBITDA, EBITDA Acumulado, Depreciação e Despesas Operacionais EBIT 2026 vs 2025 validados com sucesso. |
| ├── DRE_AH | `🟢 Homologada` | Antigravity | 2026-06-26 | Análise Horizontal e percentuais de desvio mensal validados no BQ para Receita e Res Operacional. |
| ├── DRE TRI | `🟢 Homologada` | Antigravity | 2026-06-26 | Agregações trimestrais para Q1 e Q2 (YTD) 2026 validadas com sucesso no BigQuery. |
| ├── DRE BenchMk | `🟢 Homologada` | Antigravity | 2026-06-26 | Métricas de benchmark e saldo mensal (saldo_balancete_AM) extraídos e aprovados. |
| └── DRE_expand_Benchmk | `🟢 Homologada` | Antigravity | 2026-06-26 | Comparativos mensais de benchmark de Receita, Custo, Despesa e Margem aprovados. |
| | | | | |
| **Bloco EBITDA** | | | | |
| ├── Ebitda (Mãe) | `🟢 Homologada` | Antigravity | 2026-07-03 | Homologada. Paridade visual e de dados de EBITDA YTD (1.016.280) e Receita Líquida (212.909.109) de 100% validada em 03/07/2026. |
| ├── Tendências Ebitda | `🟢 Homologada` | Antigravity | 2026-07-03 | Homologada. Evolução mensal e desvios validados ao centavo contra o BigQuery. |
| ├── Dívida Liq / EBITDA | `🟢 Homologada` | Antigravity | 2026-07-03 | Homologada. Valores de caixa e empréstimos CP/LP batidos e confirmados com exatidão contábil. |
| └── Dívida Liq / EBITDA ACU | `🟢 Homologada` | Antigravity | 2026-07-03 | Homologada. Proporções acumuladas e ratio batidos ao centavo contra o BigQuery. |
| | | | | |
| **Bloco Balanço Patrimonial (BP)** | | | | |
| ├── BP Expandido | `🟡 Em Teste` | Antigravity | 2026-06-25 | Tabelas validadas no BQ, divergências de nomenclatura mapeadas, aguardando prints. |
| ├── BP Combinado | `⭕ Pendente` | - | - | Aguardando início |
| └── BP Assinado | `⭕ Pendente` | - | - | Aguardando início |
| | | | | |
| **Outros Blocos Principais** | | | | |
| └── Prazos médios | `🟢 Homologada` | Antigravity | 2026-07-01 | Homologado com ressalva sobre as notas descritivas estáticas. |
| └── Ciclo Ope e finan | 🔴 Impedida/Erro | Antigravity | 2026-07-01 | Funcionalidade e indicadores de ciclo ausentes no portal web (apenas prazos isolados estão implementados). |
| └── Indicadores de Resultado | `🟢 Homologada` | Antigravity | 2026-07-01 | Homologado com ressalva sobre o bug do filtro de CNPJ (Empty State). |
| └── Indicadores de Liquidez | `🟢 Homologada` | Antigravity | 2026-07-01 | Homologado com 100% de exatidão para Grupo Grafigel (Dez/2023) no BigQuery. |
| └── Indic de Retorno sobre os investmentos | 🔴 Impedida/Erro | Antigravity | 2026-07-03 | Impedida. Tela de ROIC/Retorno ausente no compilado de frontend da Vercel. |
| └── Participação de Capital de Terceiros | `🟢 Homologada` | Antigravity | 2026-07-01 | Homologado com ressalva no card de empréstimos para Grafigel (Dez/2023). |
| └── Análise de Solvência | `🟢 Homologada` | Antigravity | 2026-07-01 | Homologado com 100% de exatidão para Grafigel (Dez/2023). |
| | | | | |
| **Bloco Aging (Contas a Pagar/Receber)** | | | | |
| ├── aging_list_fornecedores | 🔴 Impedida/Erro | Antigravity | 2026-07-03 | Impedida. Erro 500 na Supabase Edge Function `/planning-global-filters` (Access Denied na tabela `USUARIOS_QA` do BQ). |
| └── aging_list_clientes | 🔴 Impedida/Erro | Antigravity | 2026-07-03 | Impedida. Erro 500 na Supabase Edge Function `/planning-global-filters` (Access Denied na tabela `USUARIOS_QA` do BQ). |
| | | | | |
| **Bloco Inventário (Estoque)** | | | | |
| └── Análise ABC do Saldo de Estoque | `🟢 Homologada` | Antigravity | 2026-07-03 | Homologada. Curva ABC e totais homologados visualmente contra a view `VIZ_Ranking_Estoque` (7.001.347 total, 181 itens classe A) em 03/07/2026. |
| | | | | |
| | | | | |
| **Bloco Faturamento** | | | | |
| └── Análises Sobre o Faturamento | `🟢 Homologada` | Antigravity | 2026-07-01 | Homologado com ressalva sobre a legenda conceitual da Margem Bruta ("Faturamento - Custos"). |



*(Nota: Adicione novas linhas ou atualize os status conforme as telas avançarem para a coluna de homologação no ClickUp).*
