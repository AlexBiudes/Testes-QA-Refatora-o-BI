# Relatório de Validação de QA — DRE (Grupo Haikar)

Este relatório documenta as validações de dados e estrutura de UI/UX realizadas para a tela **DRE — Demonstração do Resultado** com base nos dados do **Grupo Haikar** no BigQuery (tabela `bi-performance.BI_QA.VIZ_BALANCETE_AUTO_BI_NEW`) e nos prints fornecidos da tela web.

---

## 🔍 1. Validação de Integridade dos Dados (Portal vs. BigQuery)

Comparamos os dados de movimentação do BigQuery contra os valores exibidos nas tabelas do portal e confirmamos que **a integridade dos valores básicos está 100% correta**. Os valores extraídos das transações do balancete batem exatamente com as linhas correspondentes da DRE no portal.

### A. Consolidado (Grupo Haikar — Todas as Empresas, Todas as Filiais)
*Período: Janeiro/2026 a Março/2026 (Acumulado)*

| Rubrica / Conta DRE | Valor no Portal (Prints 1 e 2) | Valor no BigQuery (Soma Transações) | Status |
| :--- | :---: | :---: | :---: |
| **Receita Bruta** | R$ 229.863.212,39 | R$ 229.863.212,39 | 🟢 Correto |
| **(-) Deduções da Receita Bruta** | -R$ 4.173.771,21 | -R$ 4.173.771,21 | 🟢 Correto |
| **(-) Impostos Incidentes s/ Receita** | -R$ 3.487.162,09 | -R$ 3.487.162,09 | 🟢 Correto |
| **RECEITA LÍQUIDA** | R$ 222.202.279,09 | R$ 222.202.279,09 | 🟢 Correto |
| **(-) Custos dos Produtos Vendidos** | -R$ 195.519.503,83 | -R$ 195.519.503,83 | 🟢 Correto |
| **MARGEM BRUTA** | R$ 26.682.775,26 | R$ 26.682.775,26 | 🟢 Correto |
| **Receitas Financeiras** | R$ 2.531.688,33 | R$ 2.531.688,33 | 🟢 Correto |
| **Despesas Financeiras** | -R$ 7.031.232,46 | -R$ 7.031.232,46 | 🟢 Correto |
| **Outras Receitas** | R$ 2.802.898,72 | R$ 2.802.898,72 | 🟢 Correto |
| **Outras Despesas** | -R$ 972.073,95 | -R$ 972.073,95 | 🟢 Correto |
| **(-) LUCRO LÍQUIDO ANTES DOS IMPOSTOS (LAIR)** | R$ 3.484.527,70 | R$ 3.484.527,70 | 🟢 Correto |
| **IRPJ/CSLL** | -R$ 1.035.983,61 | -R$ 1.035.983,61 | 🟢 Correto |
| **LUCRO LÍQUIDO** | R$ 2.448.544,09 | R$ 2.448.544,09 | 🟢 Correto |

---

### B. Haikar Veículos Ltda (Matriz — CNPJ 00066871000108)
*Período: Janeiro/2026 a Junho/2026 (Acumulado)*

| Rubrica / Conta DRE | Valor no Portal (Print 5) | Valor no BigQuery (Soma Transações) | Status |
| :--- | :---: | :---: | :---: |
| **Receita Bruta** | R$ 220.230.575,55 | R$ 220.230.575,55 | 🟢 Correto |
| **(-) Deduções da Receita Bruta** | -R$ 3.797.937,71 | -R$ 3.797.937,71 | 🟢 Correto |
| **(-) Impostos Incidentes s/ Receita** | -R$ 3.523.529,26 | -R$ 3.523.529,26 | 🟢 Correto |
| **RECEITA LÍQUIDA** | R$ 212.909.108,58 | R$ 212.909.108,58 | 🟢 Correto |
| **(-) Custos dos Produtos Vendidos** | -R$ 196.569.045,58 | -R$ 196.569.045,58 | 🟢 Correto |
| **MARGEM BRUTA** | R$ 16.340.063,00 | R$ 16.340.063,00 | 🟢 Correto |
| **Despesas Comerciais** | -R$ 4.738.413,04 | -R$ 4.738.413,04 | 🟢 Correto |
| **Salários e Ordenados** | -R$ 4.141.102,48 | -R$ 4.141.102,48 | 🟢 Correto |

---

## 🔴 2. Divergências Estruturais e Bugs de UI/UX Identificados

Apesar de a base de dados estar correta e os valores das subcontas estarem íntegros, identificamos **três divergências estruturais críticas de exibição e cálculo de totais na interface visual**, além de pequenas correções de texto.

### A. Divergência Crítica de Mapeamento no Grupo `(-) Despesas Gerais`
*   **Problema:** A linha pai `(-) Despesas Gerais` exibe o valor líquido de *Outras Receitas e Despesas Operacionais* (`Outras receitas operacionais` - `Outras despesas operacionais`) em vez da soma real de todas as despesas comerciais, de pessoal e administrativas listadas abaixo dela.
*   **Exemplos Identificados:**
    *   **Consolidado (Jan-Mar/2026):** O portal exibe `1.830.824,77` para `(-) Despesas Gerais`. Porém, apenas a linha filha `Despesas Comerciais` exibe `6.216.178,47`. O valor de `1.830.824,77` corresponde exatamente ao líquido de `Outras Receitas` (`2.802.898,72`) e `Outras Despesas` (`-972.073,95`).
    *   **Haikar Matriz (Jan-Jun/2026):** O portal exibe `2.504.141,93` para `(-) Despesas Gerais`. O valor correto de despesas comerciais e salários somados supera os `8.8 milhões`. Esse valor de `2.504.141,93` corresponde exatamente ao líquido de `Outras Receitas Operacionais` (`3.056.962,02`) e `Outras Despesas Operacionais` (`-552.820,09`).
*   **Ação Necessária:** Corrigir a vinculação estrutural e a fórmula de agregação da conta pai `(-) Despesas Gerais` para que some corretamente as suas contas filhas (Comerciais, Pessoal, Administrativas, Depreciação, etc.).

### B. Erro de Soma Absoluta em Linhas Pai (`Resultado Financeiro` e `Outras Receitas/Despesas`)
*   **Problema:** O portal soma os valores absolutos (sem considerar os sinais positivo/negativo) das receitas e despesas correspondentes a estes grupos, inflando o total exibido nessas linhas pai.
*   **Exemplos Identificados (Consolidado Jan-Mar/2026):**
    *   **Resultado Financeiro:** Exibe `9.562.920,79`. Esse valor é a soma absoluta de `Receitas Financeiras` (`2.531.688,33`) e `Despesas Financeiras` (`7.031.232,46`). O correto seria fazer o net: `2.531.688,33 - 7.031.232,46 = -4.499.544,13` (Prejuízo Financeiro).
    *   **(-) Outras Receitas/Despesas:** Exibe `3.774.972,67`. Esse valor é a soma absoluta de `Outras Receitas` (`2.802.898,72`) e `Outras Despesas` (`972.073,95`). O correto seria o net: `2.802.898,72 - 972.073,95 = 1.830.824,77`.
*   **Ação Necessária:** Ajustar as linhas pai para que executem o "net" (Receitas - Despesas) em vez da soma de valores absolutos na tela. *Nota: O LAIR calcula corretamente por trás usando os valores líquidos, o bug é puramente visual na exibição do total dessas linhas pai.*

### C. Incoerência no Filtro de Período (UI)
*   **Problema:** O seletor de datas no topo direito da tela (print 1) exibe `01/01/2028 a ...`, enquanto o período no card de contexto diz `01/01/2026 a ...` e as colunas da tabela exibem meses de 2026 (JAN 2026, FEV 2026, MAR 2026).
*   **Ação Necessária:** Ajustar o componente de filtro do topo para refletir a mesma data selecionada/exibida no painel.

### D. Nomes Técnicos Expostos no Rodapé
*   **Problema:** O rodapé da tabela (print 2) exibe textos de depuração: `Fonte Fato: "bi-performance.BI_QA.mart_dre_mensal"` e `Dimensão Estrutura: dim_dre_estrutura (CTE Fallback)`.
*   **Ação Necessária:** Ocultar ou traduzir essas informações de depuração para algo amigável ao usuário final (ex: "Fonte: Balancete Gerencial").

### E. Ortografia
*   **Problema:** A conta `Despesas com Alugueis` (exibida no print 3) está sem o acento gráfico.
*   **Ação Necessária:** Alterar o rótulo para `Despesas com Aluguéis`.

---

## 🛠️ 3. Status de Homologação (QA Tracker)

*   **Página:** `DRE (Mãe)`
*   **Status Atualizado:** `🔴 Impedida/Erro` (devido aos erros estruturais de soma e mapeamento de Despesas Gerais).
*   **Data de Homologação:** 25/06/2026
*   **Responsável:** Antigravity (QA)
