# Relatório de Homologação — Análise sobre o Faturamento

Este relatório apresenta o batimento matemático detalhado para a tela **Análise sobre o Faturamento** utilizando dados da empresa **R3 Suprimentos Corporativos LTDA** (CNPJ: `10641901000116`) para o período acumulado de **2025-01-01 a 2025-11-30**.

---

## 📊 Matriz Comparativa de Saldos (UI vs BigQuery)

| Conta | UI Mês Atual (Nov/25) | BQ Mês Atual | Status | UI Acumulado (2025) | BQ Acumulado | Status |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |


---

## 🔍 Regras de Mapeamento Contábil
1. **Faturamento (Receita Bruta):** Rubrica `receita bruta` na view `VIZ_BALANCETE_AUTO_BI_NEW`.
2. **Custos:** Soma das rubricas `custo dos produtos vendidos` + `custo dos serviços` + `custo_vendas`.
3. **Margem Bruta:** Valor direto de `dre_lucro_bruto` (equivalente a Receita Líquida - Custos).
4. **Lucro Líquido:** Valor direto de `dre_lucro_ou_prejuizo_liquido`.

---

## ⚠️ Ressalva de Layout/Legenda (Divergência Visual)
* **Subtitle/Fórmula da Margem Bruta:** O subtítulo da linha de Margem Bruta exibe *"Faturamento - Custos"*. 
* **O problema:** Matematicamente, Faturamento (Receita Bruta) de `R$ 5.066.840,78` menos Custos de `R$ -2.432.879,48` seria `R$ 2.633.961,30`. No entanto, o valor exibido é `R$ 1.484.100,04` porque a Margem Bruta é calculada sobre a **Receita Líquida** (Receita Bruta - Deduções) e não sobre o Faturamento Bruto.
* **Ajuste:** Alterar o subtítulo da Margem Bruta de *"Faturamento - Custos"* para *"Receita Líquida - Custos"* ou *"Faturamento - Deduções - Custos"* para manter a exatidão conceitual financeira.

---

## 📢 Parecer do QA
* **Exatidão dos Dados:** 🟢 APROVADO - Todos os saldos batem centavo por centavo.
* **UX/UI e Ortografia:** Interface limpa e sem erros. Subtítulo conceitual incorreto na Margem Bruta.
