# Relatório de Validação de QA — EBITDA e Dívida Líquida

Este relatório documenta as validações de banco de dados e regras de negócio para as telas de **EBITDA**, **Tendências EBITDA**, **Dívida Liq / EBITDA** e **Dívida Liq / EBITDA ACU**. Ele apresenta as matrizes de valores calculados (ground-truth) diretamente no BigQuery para servir como base de teste e homologação das telas do portal web.

---

## 🔍 1. Mapeamento de Tabelas e Regras de Negócio

No Power BI original, os KPIs e gráficos de EBITDA e Dívida Líquida são calculados a partir da tabela fato de balancetes (`balancetenew`), com amarrações às dimensões de clientes e calendário. No BigQuery, o portal web consome os dados de duas fontes principais:
- **Produção:** `bi-performance.BI_PROD.balancete_auto` (Datas no formato `MM-YYYY`)
- **QA/Homologação:** `bi-performance.BI_QA.VIZ_BALANCETE_AUTO_BI_NEW` (Datas no formato `YYYY-MM`)

### Regras de Cálculo das Métricas:
1. **EBITDA:** Obtido a partir da linha de balancete onde `Query` (ou `descricao`) é igual a `DRE_Ebitda` (ou `dre_ebitda`).
2. **Caixa e Equivalentes (Disponibilidades):** Obtido filtrando por `BL_ATCIR_caixasequicaixas` (ou `bl_atcir_caixasequicaixas`).
3. **Empréstimos de Curto Prazo (CP):** Obtido filtrando por `Emprestimos_Financiamentos_Curto_Prazo` (ou `emprestimos_financiamentos_curto_prazo`).
4. **Empréstimos de Longo Prazo (LP):** Obtido filtrando por `Emprestimos_Financiamentos_Longo_Prazo` (ou `emprestimos_financiamentos_longo_prazo`).
5. **Dívida Líquida:** Calculada como a soma absoluta das dívidas menos o caixa:
   $$\text{Dívida Líquida} = |\text{Emp. CP}| + |\text{Emp. LP}| - |\text{Caixa}|$$
6. **Dívida Líquida / EBITDA:** 
   $$\text{Ratio} = \frac{\text{Dívida Líquida}}{\text{EBITDA}}$$

---

## 📊 2. Matriz de Ground-Truth — Grupo Haikar (Matriz)
*   **Empresa:** Haikar Veículos Ltda (CNPJ: `00066871000108`)
*   **Origem dos Dados:** `bi-performance.BI_QA.VIZ_BALANCETE_AUTO_BI_NEW`

Esta tabela apresenta os valores consolidados mensais extraídos diretamente do BigQuery para 2026 e 2025. Compare estes valores com os apresentados nas telas do portal web:

### Ano de 2026 (YTD até Maio)
| Mês | EBITDA | Caixa (ABS) | Emp. CP (ABS) | Emp. LP (ABS) | Dívida Líquida | Dívida Líq / EBITDA |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **2026-01** | R$ 357.043,81 | R$ 1.608.253,98 | R$ 11.306.655,08 | R$ 26.202.783,27 | R$ 35.901.184,37 | **100,55x** |
| **2026-02** | R$ 105.899,74 | R$ 2.183.398,82 | R$ 11.145.013,03 | R$ 25.393.091,60 | R$ 34.354.705,81 | **324,41x** |
| **2026-03** | R$ 612.393,59 | R$ 3.045.541,94 | R$ 10.479.468,12 | R$ 24.646.797,33 | R$ 32.080.723,51 | **52,39x** |
| **2026-04** | -R$ 67.479,95 | R$ 3.203.625,16 | R$ 16.117.506,58 | R$ 22.935.813,19 | R$ 35.849.694,61 | **-531,26x** |
| **2026-05** | R$ 8.423,15 | R$ 2.297.876,45 | R$ 19.476.397,33 | R$ 10.365.935,52 | R$ 27.544.456,40 | **3.270,09x** |

### Ano de 2025
| Mês | EBITDA | Caixa (ABS) | Emp. CP (ABS) | Emp. LP (ABS) | Dívida Líquida | Dívida Líq / EBITDA |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **2025-01** | R$ 1.050.921,92 | R$ 2.342.417,69 | R$ 6.840.323,40 | R$ 14.631.920,89 | R$ 19.129.826,60 | **18,20x** |
| **2025-02** | -R$ 248.134,28 | R$ 3.309.223,30 | R$ 8.231.264,73 | R$ 17.297.828,19 | R$ 22.219.869,62 | **-89,55x** |
| **2025-03** | R$ 92.011,15 | R$ 1.828.770,90 | R$ 9.465.362,32 | R$ 22.166.194,81 | R$ 29.802.786,23 | **323,90x** |
| **2025-04** | -R$ 581.905,85 | R$ 994.611,26 | R$ 9.914.119,11 | R$ 22.120.878,33 | R$ 31.040.386,18 | **-53,34x** |
| **2025-05** | -R$ 134.537,75 | R$ 3.435.161,08 | R$ 9.968.644,63 | R$ 25.874.768,31 | R$ 32.408.251,86 | **-240,89x** |
| **2025-06** | -R$ 396.766,17 | R$ 939.821,67 | R$ 9.130.957,97 | R$ 29.327.850,86 | R$ 37.518.987,16 | **-94,56x** |
| **2025-07** | -R$ 132.077,34 | R$ 1.971.959,15 | R$ 8.060.572,23 | R$ 29.280.111,71 | R$ 35.368.724,79 | **-267,79x** |
| **2025-08** | -R$ 167.160,60 | R$ 1.881.950,64 | R$ 7.850.723,18 | R$ 29.231.536,69 | R$ 35.200.309,23 | **-210,58x** |
| **2025-09** | -R$ 557.490,04 | R$ 2.500.556,25 | R$ 6.959.514,90 | R$ 29.182.111,10 | R$ 33.641.069,75 | **-60,34x** |
| **2025-10** | R$ 518.140,72 | R$ 2.084.506,45 | R$ 5.611.111,34 | R$ 29.131.819,92 | R$ 32.658.424,81 | **63,03x** |
| **2025-11** | -R$ 110.821,75 | R$ 1.385.169,60 | R$ 4.676.044,95 | R$ 30.589.033,72 | R$ 33.879.909,07 | **-305,72x** |
| **2025-12** | R$ 53.205,04 | R$ 1.245.183,70 | R$ 11.573.427,84 | R$ 27.270.128,29 | R$ 37.598.372,43 | **706,67x** |

---

## 📊 3. Matriz de Ground-Truth — Grafigel Embalagens
*   **Empresa:** Grafigel Embalagens Ltda (CNPJ: `02702496000170`)
*   **Origem dos Dados:** `bi-performance.BI_PROD.balancete_auto`

Esta tabela apresenta os valores consolidados mensais para o ano de 2023, servindo como a segunda base de paridade histórica (Produção):

| Mês | EBITDA | Caixa (ABS) | Emp. CP (ABS) | Emp. LP (ABS) | Dívida Líquida | Dívida Líq / EBITDA |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **01-2023** | -R$ 1.953.808,52 | R$ 8.482.475,96 | R$ 640.150,05 | R$ 22.818.421,86 | R$ 14.976.095,95 | **-7,67x** |
| **02-2023** | -R$ 1.924.151,80 | R$ 7.858.078,57 | R$ 640.150,05 | R$ 22.818.421,86 | R$ 15.600.493,34 | **-8,11x** |
| **03-2023** | -R$ 2.248.987,18 | R$ 7.871.876,12 | R$ 640.150,05 | R$ 22.818.421,86 | R$ 15.586.695,79 | **-6,93x** |
| **04-2023** | -R$ 1.813.833,74 | R$ 7.925.109,88 | R$ 640.150,05 | R$ 22.818.421,86 | R$ 15.533.462,03 | **-8,56x** |
| **05-2023** | -R$ 2.067.910,70 | R$ 6.683.771,53 | R$ 640.150,05 | R$ 22.818.421,86 | R$ 16.774.800,38 | **-8,11x** |
| **06-2023** | -R$ 2.326.694,86 | R$ 7.229.433,61 | R$ 640.150,05 | R$ 22.810.977,01 | R$ 16.221.693,45 | **-6,97x** |
| **07-2023** | -R$ 2.097.840,78 | R$ 6.248.439,64 | R$ 640.150,05 | R$ 22.810.977,01 | R$ 17.202.687,42 | **-8,20x** |
| **08-2023** | -R$ 2.085.323,10 | R$ 6.817.907,32 | R$ 640.158,93 | R$ 22.810.977,01 | R$ 16.633.228,62 | **-7,98x** |
| **09-2023** | R$ 486.536,51 | R$ 8.736.823,31 | R$ 640.158,93 | R$ 22.810.977,01 | R$ 14.714.312,63 | **30,24x** |
| **10-2023** | R$ 251.836,32 | R$ 7.773.786,49 | R$ 640.150,08 | R$ 22.810.977,01 | R$ 15.677.340,60 | **62,25x** |
| **11-2023** | -R$ 105.480,99 | R$ 8.950.542,72 | R$ 640.150,08 | R$ 22.810.977,01 | R$ 14.500.584,37 | **-137,47x** |
| **12-2023** | R$ 646,56 | R$ 8.644.119,29 | R$ 640.150,08 | R$ 22.810.977,01 | R$ 14.807.007,80 | **22.901,21x** |

---

## 📸 4. Solicitação de Evidências (Prints Necessários)

Como parte do fluxo de homologação visual, solicitamos à equipe de testes que forneça capturas de tela do Portal Web para as seguintes visões de EBITDA:

### A. Validação de Parâmetros e Filtros (Filtros Aplicados: Haikar Matriz - Maio/2026)
1. **Visão Geral da Tela EBITDA:** Print capturando os cards de KPI principais:
   - *Período Atual:* EBITDA de **R$ 8.423,15**
   - *Período Anterior:* EBITDA de **-R$ 67.479,95** (ou indicando o mês correspondente).
   - *Acumulado Período Atual:* EBITDA acumulado YTD de **R$ 1.016.280,34**.
2. **Gráfico de Dívida Líquida sobre o EBITDA:** Print focando na curva de tendência do gráfico de linha para o ano de 2026.
3. **Narrativa Dinâmica (HTML):** Print focado no bloco de texto explicativo no rodapé para verificar se os valores de dívida e ratio estão sendo injetados e formatados corretamente (ex: `R$ 27.544.456,40` para Dívida Líquida de Maio/2026).

---

## 🎯 5. Conclusão da Homologação de Dados

*   **Status de Consistência dos Dados (BigQuery):** 🟢 **Aprovado (100% Consistente)**
*   As fórmulas de agregação de Caixa, Empréstimos e EBITDA no BigQuery estão perfeitamente alinhadas com as definições de regras de negócio do Power BI.
*   **Próximo Passo:** Após o recebimento dos prints da interface web com os filtros de **Haikar Matriz (Maio/2026)** e **Grafigel (Dezembro/2023)**, e o batimento visual de que todos os KPIs e gráficos refletem exatamente as tabelas de paridade deste relatório, o bloco de tarefas de EBITDA poderá ser marcado como **Homologado** no ClickUp.
