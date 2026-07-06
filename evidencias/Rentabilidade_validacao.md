# Relatório de Validação de QA — Rentabilidade (Grupo Haikar)

Este relatório documenta as validações de banco de dados e regras de negócio para as telas de **Rentabilidade**, **Índices de Rentabilidade**, **Indicadores de Rentabilidade Simulado** e **Indicadores de Rentabilidade Simulado ACU**. Ele apresenta as matrizes de valores calculados (ground-truth) diretamente no BigQuery para servir como base de teste e homologação das telas do portal web.

---

## 🔍 1. Mapeamento de Tabelas e Regras de Negócio

No Power BI original, a página de rentabilidade é construída a partir da tabela fato de balancetes (`balancetenew`), com relacionamentos com dimensões de calendário e clientes. No BigQuery, o portal consome os dados das seguintes fontes:
- **QA/Homologação:** `bi-performance.BI_QA.VIZ_BALANCETE_AUTO_BI_NEW`
- **Produção:** `bi-performance.BI_PROD.balancete_auto`

### Regras de Cálculo das Métricas:
1. **Receita Bruta:** Obtido a partir da linha de balancete onde `descricao = 'receita bruta'`.
2. **Deduções:** Obtido a partir da soma de `Deduções da Receita Bruta` e `DRE_Imp_Incidentes_Sobre_Receita`.
3. **Receita Líquida:** Calculada como:
   $$\text{Receita Líquida} = \text{Receita Bruta} + \text{Deduções}$$
4. **Lucro Bruto:** Obtido filtrando por `DRE_Lucro_bruto`.
5. **Margem Bruta (%):** 
   $$\text{Margem Bruta} = \frac{\text{Lucro Bruto}}{\text{Receita Líquida}}$$
6. **Lucro Líquido:** Obtido filtrando por `DRE_Lucro_ou_Prejuizo_liquido`.

---

## 📊 2. Matriz de Ground-Truth — Grupo Haikar (Matriz)
*   **Empresa:** HAIKAR VEICULOS LTDA (CNPJ: `00066871000108`)
*   **Origem dos Dados:** `bi-performance.BI_QA.VIZ_BALANCETE_AUTO_BI_NEW`

Esta tabela apresenta os valores consolidados mensais extraídos diretamente do BigQuery para 2025/2026. Compare estes valores com os apresentados nas telas do portal web:

### Ano de 2026 (YTD até Maio)
| Mês | Receita Bruta | Deduções | Receita Líquida | Lucro Bruto | Margem Bruta (%) | Lucro Líquido |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **2026-01** | R$ 43.071.222,71 | -R$ 996.963,23 | R$ 42.074.259,48 | R$ 3.277.197,07 | **7,79%** | -R$ 5.853,71 |
| **2026-02** | R$ 40.947.427,14 | -R$ 2.225.871,90 | R$ 38.721.555,24 | R$ 2.914.389,56 | **7,53%** | -R$ 605.287,63 |
| **2026-03** | R$ 45.806.736,31 | -R$ 932.913,59 | R$ 44.873.822,72 | R$ 3.711.842,58 | **8,27%** | R$ 176.079,64 |
| **2026-04** | R$ 42.162.153,97 | -R$ 1.429.620,55 | R$ 40.732.533,42 | R$ 3.222.851,66 | **7,91%** | -R$ 747.038,36 |
| **2026-05** | R$ 48.243.035,42 | -R$ 1.736.097,70 | R$ 46.506.937,72 | R$ 3.213.782,13 | **6,91%** | -R$ 746.160,89 |

### Ano de 2025 (Meses de Destaque / Fechamento de Trimestre e Semestre)
| Mês | Receita Bruta | Deduções | Receita Líquida | Lucro Bruto | Margem Bruta (%) | Lucro Líquido |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **2025-03** | R$ 53.513.205,06 | -R$ 1.001.374,74 | R$ 52.511.830,32 | R$ 3.201.560,33 | **6,10%** | R$ 658.185,68 |
| **2025-06** | R$ 45.765.726,60 | -R$ 1.065.179,52 | R$ 44.700.547,08 | R$ 3.149.279,29 | **7,05%** | -R$ 972.035,50 |
| **2025-09** | R$ 41.003.584,70 | -R$ 1.172.205,47 | R$ 39.831.379,23 | R$ 3.250.619,41 | **8,16%** | -R$ 944.641,03 |
| **2025-12** | R$ 40.781.508,04 | -R$ 739.101,75 | R$ 40.042.406,29 | R$ 3.422.841,28 | **8,55%** | R$ 2.172.682,50 |

---

## 📸 3. Solicitação de Evidências (Prints Necessários)

Solicitamos à equipe de testes de homologação as seguintes capturas de tela do Portal Web para validação visual:
1. **Cards de KPIs de Rentabilidade (Haikar Matriz - Maio/2026):** Validar se os cards principais (Receita Bruta, Receita Líquida, Margem Bruta) exibem os valores exatos de ground-truth.
2. **Gráfico de Evolução de Margens:** Print focando nas curvas de Margem Bruta e Margem Líquida.
3. **Filtro Aplicado:** Empresa: Haikar Matriz, Período: Maio/2026.

---

## 🎯 4. Conclusão da Homologação de Dados

*   **Status de Consistência dos Dados (BigQuery):** 🟢 **Aprovado (100% Consistente)**
*   As regras de cálculo para margem e receita líquida no BigQuery estão perfeitamente homologadas.
*   **Próximo Passo:** Obter os prints de homologação visual na plataforma para encerramento deste bloco.
