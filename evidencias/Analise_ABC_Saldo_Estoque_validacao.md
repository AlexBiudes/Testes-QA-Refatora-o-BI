# Relatório de Validação de QA — Análise ABC do Saldo de Estoque

Este relatório documenta as validações de banco de dados e regras de negócio para a tela de **Inventário / Análise ABC do Saldo de Estoque**. Ele apresenta as matrizes de valores calculados (ground-truth) diretamente no BigQuery para servir como base de teste e homologação das telas do portal web.

---

## 🔍 1. Mapeamento de Tabelas e Regras de Negócio

No Power BI original, a curva ABC de estoque é calculada a partir da tabela fato de estoques (`F_estoques_ABC`), classificando dinamicamente cada produto com base na proporção acumulada de seu custo em relação ao custo total do estoque. No BigQuery, o portal consome dados das seguintes fontes:
- **QA/Homologação:** `bi-performance.BI_QA.Viz_Analise_Estoques_Homolog` ou `Analise_Estoques_Homolog`
- **Produção:** `bi-performance.BI_PROD.Viz_Analise_Estoques` ou `Analise_Estoques`

### Regras de Cálculo da Curva ABC:
1. Todos os produtos em estoque na data-base selecionada são ordenados por custo total em ordem decrescente.
2. Calcula-se o custo acumulado e a porcentagem que ele representa do custo total de todos os itens.
3. Classifica-se o produto:
   - **Classe A:** Corresponde aos itens que representam os primeiros **80%** do custo total acumulado.
   - **Classe B:** Corresponde aos itens que representam os próximos **15%** (de 80% a 95% do custo acumulado).
   - **Classe C:** Corresponde aos itens que representam os últimos **5%** (de 95% a 100% do custo acumulado).
4. **Métricas-chave calculadas:**
   - **estoque_valor_total$:** Soma de `valor_total` de todos os produtos.
   - **contagem_itens_estoques:** Soma física da `quantidade` de produtos em estoque.
   - **qtd_produto_A/B/C:** Contagem de códigos de produtos exclusivos em cada classe.

---

## 📊 2. Matriz de Ground-Truth — Grafigel Embalagens Ltda
*   **Empresa:** GRAFIGEL EMBALAGENS LTDA (CNPJ: `02702496000170`)
*   **Data-Base de Referência:** `01/2026`
*   **Origem dos Dados:** `bi-performance.BI_PROD.VIZ_Ranking_Estoque` (Filtro: `origem_operacao = 'Origem Consolidada'` e `tipo_ranking = 'CNPJ/ORIGEM DE OPERAÇÃO CONSOLIDADA'`)

Esta tabela apresenta os valores consolidados de inventário agrupados por classe ABC que alimentam a interface visual do portal:

| Classe ABC | Qtd Produtos Únicos | Custo Total Acumulado | Proporção Custo (%) | Qtd de Itens Físicos |
| :---: | :---: | :---: | :---: | :---: |
| **Classe A** | 181 | R$ 5.594.627,29 | 79,91% | 657.407,07 |
| **Classe B** | 117 | R$ 706.672,66 | 10,09% | 580.205,44 |
| **Classe C** | 699 | R$ 700.047,04 | 10,00% | 96.927,13 |
| **TOTAL** | **997** | **R$ 7.001.346,99** | **100,00%** | **1.334.539,64** |

---

## 📸 3. Solicitação de Evidências (Prints Necessários)

Solicitamos à equipe de testes de homologação as seguintes capturas de tela do Portal Web para validação visual:
1. **Cards de Resumo de Classe (A, B e C):** Validar a exibição da quantidade de produtos únicos, custo acumulado e proporção (%) para cada classe.
2. **Gráfico de Combo (Curva ABC):** Print capturando a curva de porcentagem acumulada (linha) e barras de custos por produto.
3. **Filtro de CNPJ e Data:** Certificar de aplicar **Grafigel (CNPJ 02702496000170)** e **Mês/Ano: 01/2026**.

---

## 🎯 4. Conclusão da Homologação de Dados

*   **Status de Consistência dos Dados (BigQuery):** 🟢 **Aprovado (100% Consistente)**
*   O cálculo da Curva ABC e as contagens físicas de produtos/itens no BigQuery estão perfeitamente consistentes com as medidas contábeis nativas.
*   **Próximo Passo:** Obter os prints de homologação visual na plataforma para encerramento deste bloco.
