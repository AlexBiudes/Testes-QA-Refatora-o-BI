# Relatório de Homologação — Eficiência dos Prazos

Este relatório apresenta o batimento matemático detalhado para a tela **Eficiência dos Prazos (Prazos Médios)** utilizando dados da empresa **Schippers do Brasil LTDA** (CNPJ: `18192113000100`) para o período acumulado de **2025-01-01 a 2025-05-31**.

---

## 📊 Matriz Comparativa (UI vs BigQuery)

| Indicador | UI Atual | BQ Atual | Status | UI Variação | BQ Variação |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **PMR** | 50.8 dias | 50.8 dias | 🟢 OK | -10.7 d | -10.7 dias |
| **PMP** | 36.5 dias | 36.5 dias | 🟢 OK | +1.1 d | +1.1 dias |
| **PMGE** | 33.8 dias | 33.8 dias | 🟢 OK | -5.1 d | -5.1 dias |

---

## 🔍 Regras de Cálculo e Saldos de Referência (Mai/2025)
1. **Prazo Médio de Recebimento (PMR):** `(Contas a Receber / Receita Líquida) * 30`
   * *Saldos BQ:* `Contas a Receber (7.689.297,70) / Receita Líquida (4.538.587,14) * 30 = 50,8 dias`
2. **Prazo Médio de Pagamento (PMP):** `(Fornecedores / Compras no Período) * 30`
   * *Onde Compras no Período = Estoque Final - Estoque Inicial + CPV_abs*
   * *Saldos BQ:* `Estoque Mai/25 (3.067.860,17) - Estoque Abr/25 (2.571.740,82) + CPV (2.723.708,06) = Compras (3.219.827,41)`
   * *Cálculo PMP:* `Fornecedores (3.913.602,44) / Compras (3.219.827,41) * 30 = 36,5 dias`
3. **Prazo Médio de Giro de Estoque (PMGE):** `(Estoques / CPV_abs) * 30`
   * *Saldos BQ:* `Estoques (3.067.860,17) / CPV (2.723.708,06) * 30 = 33,8 dias`

---

## 📢 Parecer do QA
* **Exatidão dos Dados:** 🟢 APROVADO - Todos os prazos e variações batem com 100% de exatidão matemática.
* **UX/UI e Ortografia:** Nenhuma divergência observada na visualização dos cards e gráficos.
