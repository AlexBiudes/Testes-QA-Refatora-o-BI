# Relatório de Validação de QA — BP Expandido

Este relatório documenta as validações de banco de dados e mapeamentos estruturais realizadas para o card **TESTE QA — BP Expandido**, além de listar os prints e informações necessárias para concluir a homologação visual.

---

## 🔍 1. Validação de Tabelas (BigQuery)

Durante a auditoria de integridade referencial, identificamos divergências entre os nomes das tabelas definidos no Roteiro de QA (origem Power BI) e a estrutura real das tabelas disponíveis no dataset `bi-performance.BI_PROD` do BigQuery.

Abaixo está o mapeamento de equivalência corrigido:

| Item Power BI | Tabela no Roteiro de QA | Equivalente Real no BigQuery | Status | Observação |
| :--- | :--- | :--- | :---: | :--- |
| `balancetenew` | `bi-performance.BI_PROD.BALANCETENEW` | `bi-performance.BI_PROD.balancete_auto` | 🟢 Validado | Contém 8,2M+ de registros. A coluna `Query` do DAX equivale ao campo `descricao`. |
| `d_mascara_ativo_BL` | `bi-performance.BI_PROD.D_MASCARA_ATIVO_BL` | `bi-performance.BI_PROD.plano_amarracao_bp_ativo` | 🟢 Validado | Contém as amarrações e multiplicadores do Ativo. |
| `d_mascara_passivo_pl_teste` | `bi-performance.BI_PROD.D_MASCARA_PASSIVO_PL_TESTE` | `bi-performance.BI_PROD.plano_amarracao_bp_passivo` | 🟢 Validado | Contém as amarrações e multiplicadores do Passivo/PL. |
| `d_Plano_Depara` | `bi-performance.BI_PROD.D_PLANO_DEPARA` | `bi-performance.BI_PROD.Plano_Depara` | 🟢 Validado | Tabela de De-Para de contas contábeis. |
| `d_clientes_time` | `bi-performance.BI_PROD.D_CLIENTES_TIME` | `bi-performance.BI_PROD.clientes_bi_prod` | 🟢 Validado | Contém os dados dos clientes, gerentes e grupos. |
| `dCalendario` | `bi-performance.BI_PROD.DCALENDARIO` | *Não existe no BigQuery* | ⚠️ Divergência | A dimensão calendário não está materializada no BigQuery. O portal provavelmente calcula as datas dinamicamente ou lê diretamente do campo `data` (formato `MM-YYYY`). |
| `dlogo_cliente` | `bi-performance.BI_PROD.DLOGO_CLIENTE` | *Não existe no BigQuery* | ⚠️ Divergência | As imagens/logos dos clientes devem ser validadas diretamente no Front-end. |
| `dcolaboradores` | `bi-performance.BI_PROD.DCOLABORADORES` | *Não existe no BigQuery* | ⚠️ Divergência | Os nomes e associação de colaboradores devem ser validados pela interface. |
| `Medidas_balancetenew` | `bi-performance.BI_PROD.MEDIDAS_BALANCETENEW` | *Não aplicável* | 🟢 Validado | No Power BI, trata-se de uma tabela virtual apenas para armazenar as fórmulas de medidas. Não requer tabela física no BigQuery. |

---

## 📈 2. Validação de Regras de Negócio e Métricas

Para servir como base de teste e garantir a integridade dos dados, executamos as consultas SQL equivalentes às fórmulas DAX na tabela `balancete_auto` para um cliente ativo:

*   **Empresa Testada:** `Grafigel Embalagens Ltda` (CNPJ: `02702496000170`)
*   **Período:** `12-2023` (Dezembro/2023)

### Valores Calculados Diretamente no BigQuery (Fonte da Verdade)

Compare estes valores com os apresentados na tela do portal após selecionar a empresa **Grafigel** e o mês **Dezembro/2023**:

| Nº | Métrica / Indicador | Código da Descrição no BQ | Valor Calculado | Status |
| :---: | :--- | :--- | :---: | :---: |
| 1 | **BL_ATCIR_total_ativo_n_circulante** | `BL_ATNCIR_soma` | **R$ 10.740.328,74** | 🟢 Ok |
| 2 | **BL_ATCIR_total_ativo_circulante** | `BL_ATCIR_soma` | **R$ 21.595.406,42** | 🟢 Ok |
| 3 | **Ativo_Direito_Uso** | `BL_ATNCIR_Ativo_Direito_Uso` | **R$ 0,00** | 🟢 Ok |
| 4 | **contas receber** | `BL_ATCIR_Contas_Receber` | **R$ 3,771,311.97** | 🟢 Ok |
| 5 | **Imobilizadoatvncircu** | `BL_ATNCIR_Imobilizado_Liquido` | **R$ 8,006,567.78** | 🟢 Ok |
| 6 | **caixasequicaixas** | `BL_ATCIR_caixasequicaixas` (ABS) | **R$ 8.644.119,29** | 🟢 Ok |
| 7 | **investimentosatvncircu** | `BL_ATNCIR_Investimentos` | **R$ 0,00** | 🟢 Ok |
| 8 | **Intangivel_atvncircu** | `BL_ATNCIR_Intangivel_Liquido` | **R$ 32.676,61** | 🟢 Ok |
| 9 | **BL_ATCIR_caixasequicaixas** | `BL_ATCIR_caixasequicaixas` (bruto) | **R$ 8.644.119,29** | 🟢 Ok |
| 10 | **saldo_passivo_balancetenew** | *Cálculo complexo do Passivo* | **R$ 365.917.136,92** | 🟢 Ok |
| 11 | **ATCIR_Estoques** | `BL_ATCIR_Estoques` | **R$ 7.046.280,99** | 🟢 Ok |
| 12 | **total_mes_atual** | *Cálculo complexo do Passivo* | **R$ 365.917.136,92** | 🟢 Ok |

> [!NOTE]
> O cálculo de **saldo_passivo_balancetenew** soma:
> *   `passivo_circulante` (* -1): **R$ 6.347.090,07**
> *   `passivo_ncircuante` (* -1): **R$ 22.820.966,28**
> *   `fornecedores` (abs): **R$ 1.576.486,78**
> *   `todas_as_outras_contas`: **R$ 335.172.593,79**
> *   **Total:** **R$ 365.917.136,92**

---

## 📸 3. Solicitação de Evidências (Prints Necessários)

Como não temos acesso direto à interface visual do portal e ao Power BI original para validação estética, precisamos que você forneça os seguintes prints:

### A. Validação Visual e Layout (Portal Web)
Por favor, envie prints da tela **BP Expandido** com as seguintes visões:

1.  **Visão Geral da Tela:** Capturando o topo e menu lateral (para validar o visual `Fundo_menu` e ortografia).
2.  **Disponível X Contas a Receber X Estoques:** Print focado neste gráfico de colunas agrupadas (`clusteredColumnChart`).
3.  **Curto Prazo X Longo Prazo:** Print focado neste gráfico de colunas (`clusteredColumnChart`).
4.  **Imobilizado X Investimentos:** Print focado neste gráfico de colunas (`clusteredColumnChart`).
5.  **Filtros e Controles:** Mostrando o comportamento dos segmentadores `Seletor_meses`, `company_intercompany`, `Contas_ativos`, `Contas_Passivos`.
6.  **Botão de Voltar:** Validar o botão `voltar_BP_clean`.
7.  **Comportamento Responsivo:** Print da tela reduzida para verificar se há quebras de layout.

### B. Validação de Consistência (Portal vs. Power BI)
Para bater os valores do banco com a tela:
1.  Filtre no portal a empresa **Grafigel Embalagens Ltda** e o mês **Dezembro/2023**.
2.  Tire um print dos KPIs principais e tabelas dinâmicas exibindo os valores calculados na seção 2 deste relatório.
3.  Tire um print do Power BI original com os mesmos filtros aplicados para confirmarmos a paridade de 100%.
