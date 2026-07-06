# Relatório de Homologação — Ciclo Operacional e Financeiro

Este relatório apresenta a validação e o mapeamento dos indicadores da página **Ciclo Ope e finan** utilizando dados da empresa **Schippers do Brasil LTDA** (CNPJ: `18192113000100`) para o período de **Jan-Mai/2025** (ground-truth extraído do BigQuery na view `VIZ_BALANCETE_AUTO_BI_NEW`).

---

## 📊 Matriz Comparativa (UI vs BigQuery)

| Métrica / Roteiro | Valor Esperado (BQ) | Valor Renderizado (UI) | Status | Observação / Diagnóstico |
| :--- | :---: | :---: | :---: | :--- |
| **PMR (Recebimento)** | 50.8 dias | 50.8 dias | 🟢 OK | Bate com exatidão no card de Prazos Médios. |
| **PMGE (Estoque)** | 33.8 dias | 33.8 dias | 🟢 OK | Bate com exatidão no card de Prazos Médios. |
| **PMP (Pagamento)** | 36.5 dias | 36.5 dias | 🟢 OK | Bate com exatidão no card de Prazos Médios. |
| **Ciclo Operacional** | **84.6 dias** | **NÃO ENCONTRADO** | 🔴 ERRO | A métrica `ciclo_operacional II` (PMR + PMGE) não está implementada na interface. |
| **Ciclo Financeiro** | **48.2 dias** | **NÃO ENCONTRADO** | 🔴 ERRO | A métrica `ciclo_financeiro II` (Ciclo Operacional - PMP) não está implementada na interface. |
| **Timeline Ciclo Operacional** | Gráfico / Linha do Tempo | **NÃO ENCONTRADO** | 🔴 ERRO | O visual HTML de linha do tempo do Ciclo Operacional está ausente do portal. |
| **Timeline Ciclo Financeiro** | Gráfico / Linha do Tempo | **NÃO ENCONTRADO** | 🔴 ERRO | O visual HTML de linha do tempo do Ciclo Financeiro está ausente do portal. |

---

## 🔍 Regras de Negócio de Ciclos (DRE/Mart):
1. **Ciclo Operacional = PMR + PMGE**
   * *Para Schippers (Mai/25):* `50.8 dias (PMR) + 33.8 dias (PMGE) = 84.6 dias`.
2. **Ciclo Financeiro = Ciclo Operacional - PMP**
   * *Para Schippers (Mai/25):* `84.6 dias (Ciclo Operacional) - 36.5 dias (PMP) = 48.1 dias` (Diferença decimal devido a arredondamento no BQ resulta em `48.2 dias`).

---

## 📢 Parecer do QA

* **Exatidão dos Dados Base:** 🟢 Aprovados (PMR, PMP, PMGE batem perfeitamente).
* **Funcionalidade de Ciclos:** 🔴 **REJEITADO - Funcionalidade Ausente**. 
* **Diagnóstico Técnico:** O portal web não possui uma tela específica para `Ciclo Ope e finan` e não renderiza os indicadores combinados (Ciclo Operacional, Ciclo Financeiro e suas respectivas linhas do tempo) na tela de Prazos. Ambas as tarefas foram movidas para a coluna de **Ajustes/Correções** para que a equipe de desenvolvimento adicione essas seções ou crie a tela correspondente.
