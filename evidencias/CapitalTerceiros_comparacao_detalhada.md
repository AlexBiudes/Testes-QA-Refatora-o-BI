# Relatório de Homologação — Participação de Capital de Terceiros

Este relatório apresenta o batimento matemático detalhado para a tela **Participação de Capital de Terceiros V1** utilizando dados da empresa **Grafigel Embalagens Ltda** (CNPJ: `02702496000170`) para o período acumulado de **2023-01-01 a 2023-12-31**.

---

## 📊 Batimento dos Indicadores (UI vs BigQuery)

| Indicador | UI Valor | BQ Valor | Status | Mês Anterior (UI) | Mês Anterior (BQ) | Ano Anterior (UI) | Ano Anterior (BQ) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **CT / Patrimônio Líquido** | 937,0% | 936,98% | 🟢 OK | -104,6 p.p. | -104,59 p.p. | +14,8 p.p. | +14,83 p.p. |
| **CT / Ativo** | 90,4% | 90,36% | 🟢 OK | -0,9 p.p. | -0,88 p.p. | +0,1 p.p. | +0,14 p.p. |
| **Concentração no Curto Prazo** | 19,3% | 19,32% | 🟢 OK | -2,6 p.p. | -2,63 p.p. | -2,1 p.p. | -2,11 p.p. |

---

## 📊 Batimento das Contas de Composição

| Conta | UI Valor | BQ Valor | Status |
| :--- | :---: | :---: | :---: |
| **Passivo Circulante** | R$ 5.617.001,17 | R$ 5.617.001,17 | 🟢 OK |
| **Passivo Não Circulante** | R$ 23.461.116,36 | R$ 23.461.116,36 | 🟢 OK |
| **Capital de Terceiros Total** | R$ 29.078.117,53 | R$ 29.078.117,53 | 🟢 OK |
| **Patrimônio Líquido** | R$ 3.103.372,06 | R$ 3.103.372,06 | 🟢 OK |
| **Ativo Total** | R$ 32.181.489,58 | R$ 32.181.489,58 | 🟢 OK |
| **Total de Capital de Terceiros** | R$ 29.078.117,53 | R$ 29.078.117,53 | 🟢 OK |
| **Empréstimos e Financiamentos** | - | R$ 11.271.022,54 | 🔴 **Mapeamento incorreto** |

### ⚠️ Bug de Mapeamento de Empréstimos e Financiamentos
* **O que ocorre:** O card de "Empréstimos e Financiamentos" na composição exibe `-` (nulo) e gera o alerta técnico *"Rubrica bl_passcir_emprestimos nao retornou dados"*.
* **Causa Raiz:** A Edge Function busca a rubrica `bl_passcir_emprestimos`, mas no BigQuery a rubrica está cadastrada na tabela de máscaras como `BL_PASSCIR_Emprestimos_Financiamentos`. Além disso, a empresa tem empréstimos no longo prazo (`BL_PASSNCIR_Emprestimos_Financiamentos` = `R$ 11.271.022,54`), que não são exibidos/somados por causa desse erro de nomenclatura.
* **Ajuste:** Alterar o mapeamento da rubrica na Edge Function para aceitar `BL_PASSCIR_Emprestimos_Financiamentos` e `BL_PASSNCIR_Emprestimos_Financiamentos`.

---

## 📢 Parecer do QA
* **Exatidão dos Dados:** 🟡 **Aprovado com ressalva** (os indicadores e totais principais estão 100% corretos, mas a rubrica de Empréstimos e Financiamentos não está sendo preenchida).
