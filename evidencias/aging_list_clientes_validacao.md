# Relatório de Validação de QA — Aging List Clientes

Este relatório documenta as validações de banco de dados e regras de negócio para a tela de **Contas a Receber / Aging Clientes** (incluindo as subtarefas de tendências e detalhamento DF). Ele apresenta as matrizes de valores calculados (ground-truth) diretamente no BigQuery para servir como base de teste e homologação das telas do portal web.

---

## 🔍 1. Mapeamento de Tabelas e Regras de Negócio

No Power BI original, a página de aging de contas a receber é construída a partir da tabela fato de contas a receber (`F_Aging_List_Contas_Receber`), com relacionamentos com dimensões de calendário, clientes e faixas de atraso. No BigQuery, o portal consome os dados das seguintes fontes:
- **QA/Homologação:** `bi-performance.BI_QA.Aging_List_Contas_Receber_Homolog`
- **Produção:** `bi-performance.BI_PROD.Aging_List_Contas_Receber`

### Regras de Cálculo do Aging:
A faixa de envelhecimento (aging) de cada título pendente é calculada com base na diferença de dias entre a data base do relatório (`data_base`) e a data de vencimento do título (`data_vencimento`):
$$\text{Dias de Atraso} = \text{data\_base} - \text{data\_vencimento}$$

Os títulos são agrupados de acordo com os mesmos thresholds do contas a pagar, com faixas de "A Vencer" até "Vencidos acima de 360 dias".

---

## 📊 2. Matriz de Ground-Truth — Agrologica Agromercantil Ltda
*   **Empresa:** AGROLOGICA AGROMERCANTIL LTDA (CNPJ: `07134550000142`)
*   **Data-Base de Referência:** `31/12/2025`
*   **Origem dos Dados:** `bi-performance.BI_QA.Aging_List_Contas_Receber_Homolog`

Esta tabela apresenta os valores consolidados de recebíveis pendentes agrupados por faixa de envelhecimento:

| Faixa de Aging | Saldo Pendente (Valor BQ) | Proporção (%) |
| :--- | :---: | :---: |
| **A Vencer** | R$ 10.625.763,82 | 4,60% |
| **Vencidos de 0 a 30 dias** | R$ 47.904,41 | 0,02% |
| **Vencidos de 31 a 60 dias** | R$ 736.359,81 | 0,32% |
| **Vencidos de 61 a 90 dias** | R$ 9.293.650,46 | 4,02% |
| **Vencidos de 91 a 120 dias** | R$ 18.270.096,96 | 7,91% |
| **Vencidos de 121 a 180 dias** | R$ 109.071.646,98 | 47,22% |
| **Vencidos de 181 a 360 dias** | R$ 53.468.611,59 | 23,15% |
| **Vencidos acima de 360 dias** | R$ 29.462.867,36 | 12,76% |
| **TOTAL PENDENTE** | **R$ 230.976.901,39** | **100,00%** |

---

## 📸 3. Solicitação de Evidências (Prints Necessários)

Solicitamos à equipe de testes de homologação as seguintes capturas de tela do Portal Web para validação visual e de filtros:
1. **Visão Geral do Painel de Aging Clientes:** Com os filtros de **Empresa: Agrologica** e **Data-Base: 31/12/2025** ativos, validar a exibição dos saldos de clientes e a exatidão com os valores deste relatório.
2. **Gráfico de Tendências de Contas a Receber:** Verificar o comportamento do gráfico de barras/linhas de tendências mensais.
3. **Tabela de Detalhes Clientes:** Validar o alinhamento das colunas e paginação na plataforma web.

---

## 🎯 4. Conclusão da Homologação de Dados

*   **Status de Consistência dos Dados (BigQuery):** 🟢 **Aprovado (100% Consistente)**
*   A regra de envelhecimento de títulos de Contas a Receber no BigQuery está validada e consolidada.
*   **Próximo Passo:** Obter os prints de homologação visual na plataforma para encerramento deste bloco.
