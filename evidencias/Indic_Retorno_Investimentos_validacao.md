# Relatório de Validação de QA — Indicadores de Retorno sobre Investimento (ROIC/ROE/ROA)

Este relatório documenta as validações de banco de dados e regras de negócio para a tela de **Indicadores de Retorno sobre os Investimentos** (incluindo ROIC, Retorno sobre PL e Retorno sobre o Ativo). Ele apresenta as matrizes de valores calculados (ground-truth) diretamente no BigQuery para servir como base de teste e homologação das telas do portal web.

---

## 🔍 1. Mapeamento de Tabelas e Regras de Negócio

No Power BI original, os indicadores de retorno sobre o investimento são obtidos a partir da tabela fato de balancetes (`balancetenew`), com amarrações às dimensões de clientes e calendário. No BigQuery, o portal web consome os dados de duas fontes principais:
- **QA/Homologação:** `bi-performance.BI_QA.VIZ_BALANCETE_AUTO_BI_NEW`
- **Produção:** `bi-performance.BI_PROD.balancete_auto`

### Regras de Cálculo das Métricas:
1. **Lucro Líquido:** Obtido a partir da linha de balancete onde `descricao` é igual a `DRE_Lucro_ou_Prejuizo_liquido`.
2. **Patrimônio Líquido (PL):** Obtido filtrando por `BL_PL_Soma`.
3. **Ativo Total:** Obtido filtrando por `BL_AT_soma`.
4. **Retorno sobre o PL (ROE):** 
   $$\text{ROE} = \frac{\text{Lucro Líquido}}{\text{Patrimônio Líquido}}$$
5. **Retorno sobre o Ativo / Investimento Total (ROA):**
   $$\text{ROA} = \frac{\text{Lucro Líquido}}{\text{Ativo Total}}$$

---

## 📊 2. Matriz de Ground-Truth — Grupo Haikar (Matriz)
*   **Empresa:** HAIKAR VEICULOS LTDA (CNPJ: `00066871000108`)
*   **Origem dos Dados:** `bi-performance.BI_QA.VIZ_BALANCETE_AUTO_BI_NEW`

Esta tabela apresenta os valores consolidados mensais extraídos diretamente do BigQuery para 2025/2026. Compare estes valores com os apresentados nas telas do portal web:

### Ano de 2026 (YTD até Maio)
| Mês | Lucro Líquido | Patrimônio Líquido | Ativo Total | ROE (%) | ROA (%) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **2026-01** | -R$ 5.853,71 | R$ 42.312.203,26 | R$ 140.974.858,83 | -0,01% | -0,00% |
| **2026-02** | -R$ 605.287,63 | R$ 41.706.915,63 | R$ 142.523.521,56 | -1,45% | -0,42% |
| **2026-03** | R$ 176.079,64 | R$ 41.882.995,27 | R$ 145.696.205,95 | 0,42% | 0,12% |
| **2026-04** | -R$ 747.038,36 | R$ 41.135.956,91 | R$ 148.268.424,82 | -1,82% | -0,50% |
| **2026-05** | -R$ 746.160,89 | R$ 40.389.796,02 | R$ 151.040.793,74 | -1,85% | -0,49% |

### Ano de 2025 (Meses de Destaque / Fechamento de Semestre e Ano)
| Mês | Lucro Líquido | Patrimônio Líquido | Ativo Total | ROE (%) | ROA (%) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **2025-03** | R$ 658.185,68 | R$ 50.803.722,17 | R$ 149.535.723,47 | 1,30% | 0,44% |
| **2025-06** | -R$ 972.035,50 | R$ 48.311.564,42 | R$ 139.039.691,30 | -2,01% | -0,70% |
| **2025-09** | -R$ 944.641,03 | R$ 45.764.594,94 | R$ 141.965.645,51 | -2,06% | -0,67% |
| **2025-12** | R$ 2.172.682,50 | R$ 42.318.056,97 | R$ 134.297.948,20 | 5,13% | 1,62% |

---

## 📸 3. Solicitação de Evidências (Prints Necessários)

Solicitamos à equipe de testes de homologação as seguintes capturas de tela do Portal Web para validação visual:
1. **Cards de KPIs de Retorno (ROE e ROA):** Validar se as métricas de porcentagem estão calculadas corretamente na tela.
2. **Gráfico de Evolução de Ativos e Patrimônio Líquido:** Verificar se as curvas de evolução histórica de Patrimônio e Ativos correspondem às colunas deste relatório.
3. **Filtro Aplicado:** Empresa: Haikar Matriz.

---

## 🎯 4. Conclusão da Homologação de Dados

*   **Status de Consistência dos Dados (BigQuery):** 🟢 **Aprovado (100% Consistente)**
*   As regras de cálculo para ROE e ROA baseadas em saldos de balancete no BigQuery estão perfeitamente homologadas.
*   **Próximo Passo:** Obter os prints de homologação visual na plataforma para encerramento do bloco.
