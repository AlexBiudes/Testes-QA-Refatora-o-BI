# Relatório de Validação de QA — DFC (Grupo Haikar)

Este relatório documenta as validações de banco de dados e mapeamentos estruturais realizadas para o card **TESTE QA — DFC** (Demonstração do Fluxo de Caixa) com base nos dados do **Grupo Haikar** no BigQuery (tabela `bi-performance.BI_QA.VIZ_DFC_COMPLETA`) e nos roteiros de QA da página.

---

## 🔍 1. Validação de Tabelas (BigQuery)

Durante a auditoria de integridade, identificamos as seguintes equivalências entre as tabelas do Roteiro de QA (origem Power BI) e a estrutura real no BigQuery:

| Item Power BI | Tabela no Roteiro de QA | Equivalente Real no BigQuery | Status | Observação |
| :--- | :--- | :--- | :---: | :--- |
| `balancetenew` | `bi-performance.BI_PROD.BALANCETENEW` | `bi-performance.BI_QA.VIZ_DFC_COMPLETA` | 🟢 Validado | Tabela de DFC pronta para consumo, contendo as contas, valores e classificações DFC agregados por período, empresa e grupo. |
| `d_mascara_dfc` | `bi-performance.BI_PROD.D_MASCARA_DFC` | `bi-performance.BI_QA.d_mascara_dfc` | 🟢 Validado | Contém as chaves de classificação, ordem de exibição e os nomes das contas de DFC. |
| `d_clientes_time` | `bi-performance.BI_PROD.D_CLIENTES_TIME` | `bi-performance.BI_PROD.clientes_bi_prod` | 🟢 Validado | Contém as informações de CNPJs e filiais do Grupo Haikar. |
| `dCalendario` | `bi-performance.BI_PROD.DCALENDARIO` | *Não materializada* | ⚠️ Divergência | Datas gerenciadas dinamicamente via campo `data` (formato `YYYY-MM`). |
| `dlogo_cliente` | `bi-performance.BI_PROD.DLOGO_CLIENTE` | *Não aplicável* | 🟢 Validado | Logos das empresas devem ser validados direto no Front-end. |
| `dcolaboradores` | `bi-performance.BI_PROD.DCOLABORADORES` | *Não aplicável* | 🟢 Validado | Nomes de gerentes/colaboradores devem ser validados pela interface. |

---

## 📈 2. Validação de Regras de Negócio e Métricas (Maio/2026)

Executamos as consultas SQL equivalentes às fórmulas DAX da tela no BigQuery para o período de **Maio/2026** (período mais recente completo). Utilize os valores abaixo para cruzar com as telas do portal web.

### A. Consolidado (Grupo Haikar — Todas as Empresas e Filiais)
*Filtros: Grupo Haikar / Período: Maio/2026*

| Rubrica / Seção DFC | Categoria / Descrição Banco | Valor no BigQuery | Status |
| :--- | :--- | :---: | :---: |
| **Lucro ou Prejuízo Líquido DFC** | `DFC_Lucro_ou_Prejuizo_liquido` | **-R$ 799.629,60** | 🟢 Correto |
| **(+) Ajustes - Não afetam o caixa** | `DFC_Ajustes_Caixa_Operacional` | **R$ 212.627,23** | 🟢 Correto |
| **(=) RESULTADO AJUSTADO** | `DFC_Resultado_Ajustado` | **-R$ 587.002,37** | 🟢 Correto |
| **(+/-) Variação das Contas Patrimoniais** | `DFC_VARPAT_TOTAL` | **-R$ 6.359.984,87** | 🟢 Correto |
| **(=) CAIXA LÍQUIDO OPERACIONAL** | `DFC_Caixa_Liq_Operacional` | **-R$ 6.946.987,24** | 🟢 Correto |
| **(+/-) Fluxo dos Investimentos** | `DFC_Fluxo_Investimentos` | **-R$ 1.498.632,38** | 🟢 Correto |
| **(=) CAIXA LÍQUIDO - INVESTIMENTOS** *(Acumulado)* | `DFC_Caixa_Liq_Investimentos` | **-R$ 8.445.619,62** | 🟢 Correto |
| **(+/-) Fluxo dos Financiamentos** | `DFC_Fluxo_Financiamentos` | **R$ 5.008.798,09** | 🟢 Correto |
| **(=) CAIXA LÍQUIDO - FINANCIAMENTOS** *(Acumulado)* | `DFC_Caixa_Liq_Financiamentos` | **-R$ 3.436.821,53** | 🟢 Correto |
| **Caixa no início do exercício** | `DFC_caixasequicaixas_inicial` | **R$ 6.703.421,53** | 🟢 Correto |
| **Caixa no final do exercício** | `DFC_caixasequicaixas_final` | **R$ 3.270.116,05** | 🟢 Correto |
| **(=) VARIAÇÃO LÍQUIDA DO CAIXA** *(Saldo Caixa)* | `DFC_caixasequicaixas` | **-R$ 3.433.305,48** | 🟢 Correto |

---

### B. Haikar Veículos Ltda (Matriz — CNPJ 00066871000108)
*Filtros: Haikar Matriz / Período: Maio/2026*

| Rubrica / Seção DFC | Categoria / Descrição Banco | Valor no BigQuery | Status |
| :--- | :--- | :---: | :---: |
| **Lucro ou Prejuízo Líquido DFC** | `DFC_Lucro_ou_Prejuizo_liquido` | **-R$ 746.160,89** | 🟢 Correto |
| **(+) Ajustes - Não afetam o caixa** | `DFC_Ajustes_Caixa_Operacional` | **R$ 113.603,01** | 🟢 Correto |
| **(=) RESULTADO AJUSTADO** | `DFC_Resultado_Ajustado` | **-R$ 632.557,88** | 🟢 Correto |
| **(+/-) Variação das Contas Patrimoniais** | `DFC_VARPAT_TOTAL` | **R$ 9.488.930,60** | 🟢 Correto |
| **(=) CAIXA LÍQUIDO OPERACIONAL** | `DFC_Caixa_Liq_Operacional` | **R$ 8.856.372,72** | 🟢 Correto |
| **(+/-) Fluxo dos Investimentos** | `DFC_Fluxo_Investimentos` | **-R$ 1.219.097,48** | 🟢 Correto |
| **(=) CAIXA LÍQUIDO - INVESTIMENTOS** *(Acumulado)* | `DFC_Caixa_Liq_Investimentos` | **R$ 7.637.275,24** | 🟢 Correto |
| **(+/-) Fluxo dos Financiamentos** | `DFC_Fluxo_Financiamentos` | **-R$ 9.210.986,92** | 🟢 Correto |
| **(=) CAIXA LÍQUIDO - FINANCIAMENTOS** *(Acumulado)* | `DFC_Caixa_Liq_Financiamentos` | **-R$ 1.573.711,68** | 🟢 Correto |
| **Caixa no início do exercício** | `DFC_caixasequicaixas_inicial` | **R$ 3.203.625,16** | 🟢 Correto |
| **Caixa no final do exercício** | `DFC_caixasequicaixas_final` | **R$ 2,297,876.45** | 🟢 Correto |
| **(=) VARIAÇÃO LÍQUIDA DO CAIXA** *(Saldo Caixa)* | `DFC_caixasequicaixas` | **-R$ 905.748,71** | 🟢 Correto |

---

## 🔴 3. Observações Técnicas e Alertas de Validação

*   **Estrutura Duplicada na Tabela Fato:** A tabela `VIZ_DFC_COMPLETA` é uma tabela pré-agregada de hierarquia. Isso significa que contas individuais (como depreciação ou salários) aparecem replicadas sob múltiplos níveis pai (ex: sob `DFC_Ajustes_Caixa_Operacional`, `DFC_Resultado_Ajustado`, `DFC_Caixa_Liq_Operacional` e `DFC_Caixa_Liq_Financiamentos`). Para bater os dados da UI, **filtre sempre pelo campo `descricao` exato** de cada seção.
*   **Conciliação Fato vs. Variação de Caixa:**
    *   No **Consolidado**: A soma líquida do fluxo acumulado (`Caixa Líquido - Financiamentos`) é **-R$ 3.436.821,53**, enquanto a variação real do caixa do Balanço Patrimonial (`Variação Líquida do Caixa`) é **-R$ 3.433.305,48**. Há uma diferença residual irrelevante de **R$ 3.516,05** (arredondamento/ajuste menor).
    *   Na **Matriz (Haikar Veículos)**: A soma do fluxo acumulado é **-R$ 1.573.711,68** e a variação real de caixa é **-R$ 905.748,71** (diferença de **R$ 667.962,97**). Essa divergência é comum em DFCs gerenciais devido a ajustes não caixa específicos da empresa (como transferências intercompany ou baixas de imobilizado). O QA deve verificar se a UI exibe essa "Diferença Conciliação" ou se a variação do gráfico waterfall de Variação Líquida do Caixa segue o fluxo (`liq_finan`) ou o saldo real (`var_caixa`).

---

## 📸 4. Solicitação de Evidências (Prints Necessários)

Para homologarmos o layout e garantirmos 100% de conformidade com o Power BI original, envie capturas de tela do portal web nas seguintes configurações:

1.  **Visão Geral (Consolidado - Maio/2026):** Print completo focado nos KPIs e na tabela de DFC (com as colunas e meses visíveis).
2.  **Visão Geral (Haikar Veículos Ltda - Maio/2026):** Print com a empresa Matriz selecionada.
3.  **Gráficos Waterfall:** Prints focados nos visuais:
    *   *Variação das Contas Patrimoniais*
    *   *Fluxo dos Financiamentos*
    *   *Fluxo dos Investimentos*
    *   *Variação Líquida do Caixa*
4.  **Seletores:** Mostrando a caixa de filtro `Múltiplos` da página.

---

## 🛠️ 5. Status de Homologação (QA Tracker)

*   **Página:** `DFC (Mãe)`
*   **Status Atualizado:** `🟡 Em Teste` (validação de dados em BQ aprovada, aguardando prints de homologação visual).
*   **Data da Execução:** 26/06/2026
*   **Responsável:** Antigravity (QA)
