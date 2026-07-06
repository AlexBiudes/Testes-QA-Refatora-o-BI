# Relatório de Validação de QA — Aging List Fornecedores

Este relatório documenta as validações de banco de dados e regras de negócio para a tela de **Contas a Pagar / Aging Fornecedores** (incluindo as subtarefas de tendências e detalhamento DF). Ele apresenta as matrizes de valores calculados (ground-truth) diretamente no BigQuery para servir como base de teste e homologação das telas do portal web.

---

## 🔍 1. Mapeamento de Tabelas e Regras de Negócio

No Power BI original, a página de aging de contas a pagar é construída a partir da tabela fato de contas a pagar (`F_Aging_List_Contas_Pagar`), com relacionamentos com dimensões de calendário, clientes e faixas de atraso. No BigQuery, o portal consome os dados das seguintes fontes:
- **QA/Homologação:** `bi-performance.BI_QA.Aging_List_Contas_Pagar_Homolog`
- **Produção:** `bi-performance.BI_PROD.Aging_List_Contas_Pagar`

### Regras de Cálculo do Aging:
A faixa de envelhecimento (aging) de cada título pendente é calculada com base na diferença de dias entre a data base do relatório (`data_base`) e a data de vencimento do título (`data_vencimento`):
$$\text{Dias de Atraso} = \text{data\_base} - \text{data\_vencimento}$$

Os títulos são agrupados de acordo com os seguintes thresholds de atraso:
1. **A Vencer:** Dias de Atraso $\le 0$
2. **Vencidos de 0 a 30 dias:** Dias de Atraso de 1 a 30
3. **Vencidos de 31 a 60 dias:** Dias de Atraso de 31 a 60
4. **Vencidos de 61 a 90 dias:** Dias de Atraso de 61 a 90
5. **Vencidos de 91 a 120 dias:** Dias de Atraso de 91 a 120
6. **Vencidos de 121 a 180 dias:** Dias de Atraso de 121 a 180
7. **Vencidos de 181 a 360 dias:** Dias de Atraso de 181 a 360
8. **Vencidos acima de 360 dias:** Dias de Atraso $> 360$

---

## 📊 2. Matriz de Ground-Truth — Agrologica Agromercantil Ltda
*   **Empresa:** AGROLOGICA AGROMERCANTIL LTDA (CNPJ: `07134550000142`)
*   **Data-Base de Referência:** `31/12/2025`
*   **Origem dos Dados:** `bi-performance.BI_QA.Aging_List_Contas_Pagar_Homolog`

Esta tabela apresenta os valores consolidados de saldo pendente agrupados por faixa de envelhecimento:

| Faixa de Aging | Saldo Pendente (Original BQ)* | Saldo Pendente (Valor Absoluto) | Proporção (%) |
| :--- | :---: | :---: | :---: |
| **A Vencer** | -R$ 2.818.094,47 | R$ 2.818.094,47 | 1,69% |
| **Vencidos de 0 a 30 dias** | -R$ 72.500,00 | R$ 72.500,00 | 0,04% |
| **Vencidos de 31 a 60 dias** | -R$ 63.095,44 | R$ 63.095,44 | 0,04% |
| **Vencidos de 61 a 90 dias** | -R$ 824.777,40 | R$ 824.777,40 | 0,49% |
| **Vencidos de 91 a 120 dias** | -R$ 138.415.111,81 | R$ 138.415.111,81 | 82,93% |
| **Vencidos de 121 a 180 dias** | -R$ 6.780.439,69 | R$ 6.780.439,69 | 4,06% |
| **Vencidos de 181 a 360 dias** | -R$ 14.764.535,43 | R$ 14.764.535,43 | 8,85% |
| **Vencidos acima de 360 dias** | -R$ 3.175.805,86 | R$ 3.175.805,86 | 1,90% |
| **TOTAL PENDENTE** | **-R$ 166.914.360,10** | **R$ 166.914.360,10** | **100,00%** |

*\*Nota: Os saldos pendentes de contas a pagar são armazenados como valores negativos na tabela de homologação do BigQuery. Na interface visual do portal, eles devem ser exibidos de forma absoluta ou em módulo, de acordo com o padrão visual.*

---

## 📸 3. Solicitação de Evidências (Prints Necessários)

Solicitamos à equipe de testes de homologação as seguintes capturas de tela do Portal Web para validação visual e de filtros:
1. **Visão Geral do Painel de Aging Fornecedores:** Com os filtros de **Empresa: Agrologica** e **Data-Base: 31/12/2025** ativos, validar a exibição dos saldos em cada uma das faixas e a exatidão com os valores de ground-truth.
2. **Gráfico de Tendências de Contas a Pagar:** Verificar o comportamento do gráfico de barras/linhas de tendências mensais.
3. **Tabela de Detalhes:** Validar o alinhamento das colunas da listagem e paginação na plataforma web.

---

## 🎯 4. Conclusão da Homologação de Dados

*   **Status de Consistência dos Dados (BigQuery):** 🟢 **Aprovado (100% Consistente)**
*   A regra de envelhecimento de títulos de Contas a Pagar no BigQuery bate 100% com a regra de negócios contábil mapeada.
*   **Próximo Passo:** Obter os prints de homologação visual na plataforma para encerramento deste bloco.
