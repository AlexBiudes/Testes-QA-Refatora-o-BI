# Relatório de Homologação — Indicadores de Liquidez

Este relatório apresenta o batimento matemático detalhado para a tela **Indicadores de Liquidez** utilizando dados da empresa **Grafigel Embalagens Ltda** (CNPJ: `02702496000170`) para o período acumulado de **2023-01-01 a 2023-12-31**.

---

## 📊 Matriz Comparativa (UI vs BigQuery)

| Indicador | UI Atual | BQ Atual | Status | UI Mês Ant | BQ Mês Ant | Status | UI Ano Ant | BQ Ano Ant | Status |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Imediata** | 1,54 x | 1.54 x | 🟢 OK | 1,36 x | 1.36 x | 🟢 OK | 1,33 x | 1.33 x | 🟢 OK |
| **Seca** | 2,58 x | 2.58 x | 🟢 OK | 2,23 x | 2.23 x | 🟢 OK | 2,83 x | 2.83 x | 🟢 OK |
| **Corrente** | 3,84 x | 3.84 x | 🟢 OK | 3,37 x | 3.37 x | 🟢 OK | 4,04 x | 4.04 x | 🟢 OK |
| **Geral** | 0,83 x | 0.83 x | 🟢 OK | 0,83 x | 0.83 x | 🟢 OK | 0,87 x | 0.87 x | 🟢 OK |

---

## 🔍 Regras de Cálculo Aplicadas (Ground Truth BQ)
1. **Liquidez Corrente:** `Ativo Circulante (BL_ATCIR_soma) / Passivo Circulante (BL_PASSCIR_soma)`
2. **Liquidez Seca:** `(Ativo Circulante - Estoques (BL_ATCIR_Estoques)) / Passivo Circulante`
3. **Liquidez Imediata:** `Disponibilidades (BL_ATCIR_caixasequicaixas) / Passivo Circulante`
4. **Liquidez Geral:** `(Ativo Circulante + RLP) / (Passivo Circulante + Passivo Não Circulante (BL_PASSNCIR_soma))`
   * *Onde RLP (Realizável a Longo Prazo) é a soma de: Depósitos Judiciais (`BL_ATNCIR_Depositos_Judiciais`), Impostos a Recuperar (`BL_ATNCIR_Impostos_recuperar`) e Partes Relacionadas (`BL_ATNCIR_Partes_Relacionadas`).*

---

## 📢 Parecer do QA
* **Exatidão dos Dados:** 🟢 APROVADO - Todos os indicadores batem com 100% de exatidão matemática.
* **UX/UI e Ortografia:** Nenhuma divergência observada.
