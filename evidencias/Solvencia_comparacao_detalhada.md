# Relatório de Homologação — Análise de Solvência do Negócio

Este relatório apresenta o batimento matemático detalhado para a tela **Análise de Solvência do Negócio (Fator de Kanitz)** utilizando dados da empresa **Grafigel Embalagens Ltda** (CNPJ: `02702496000170`) para o período acumulado de **2023-01-01 a 2023-12-31**.

---

## 📊 Memória de Cálculo do Fator de Kanitz (Z-Score)

| Indicador | Peso | Valor do Índice (UI) | Valor do Índice (BQ) | Contribuição (UI) | Contribuição (BQ) | Status |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Rentabilidade do PL** | 0,05 | 0,00 | 0.0010 | +0,00 | +0.0000 | 🟢 OK |
| **Liquidez Geral** | 1,65 | 0,83 | 0.8322 | +1,37 | +1.3732 | 🟢 OK |
| **Liquidez Seca** | 3,55 | 2,58 | 2.5821 | +9,17 | +9.1666 | 🟢 OK |
| **Liquidez Corrente** | -1,06 | 3,84 | 3.8366 | -4,07 | -4.0668 | 🟢 OK |
| **Endividamento Total** | -0,33 | 9,37 | 9.3698 | -3,09 | -3.0920 | 🟢 OK |
| **Score Final (Z)** | | **3,38** | **3.3810** | **3,38** | **3.3810** | 🟢 OK |

* **Formula de Kanitz:** `Z = 0.05*X1 + 1.65*X2 + 3.55*X3 - 1.06*X4 - 0.33*X5`
* **Classificação de Faixa:** `3.38` está na **Área de Solvência confortável** (Z > 0).

---

## 📢 Parecer do QA
* **Exatidão dos Dados:** 🟢 **APROVADO** - O Z-Score e todas as suas contas de ponderação batem centavo por centavo com os dados do BigQuery.
* **UX/UI e Ortografia:** Sem divergências observadas.
