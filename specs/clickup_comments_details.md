# ClickUp Comments Details

## 📌 TESTE QA — BP Expandido (ID: `86e1xkcbc`)

**Total comments:** 1

### 👤 Alex Biudes

```text
Prezado Diego, bom dia.

Realizamos a validação dos dados no BigQuery e o cruzamento com as telas de homologação do **Balanço Patrimonial V1** (prints anexados). A consistência de saldos no banco de dados está aprovada.

Para finalizar a homologação, solicitamos o ajuste dos seguintes pontos visuais na tela:

1. **Exibição de Sinais no Passivo:** Na tabela de **Passivo Circulante**, os valores de *Obrigações Sociais e Fiscais*, *Empréstimos e Financiamentos* e *Outros Passivos Circulantes* estão sendo exibidos como negativos (em vermelho e com parênteses). O mesmo ocorre no **Exigível a Longo Prazo** (Passivo Não Circulante). Favor ajustar para **valores positivos**, de modo a manter a consistência matemática com os totalizadores.
2. **Correção Ortográfica:** Ajustar a rubrica `Lucros/Prejuizos Acumulados` para **`Lucros/Prejuízos Acumulados`** (com acento).
3. **Símbolo Monetário:** Corrigir o símbolo no card de Diferença Patrimonial de `RS` para **`R$`** (ex: `R$ 0` ou `R$ (0)`).
4. **Tratamento de Arredondamento:** Tratar o valor no card de Diferença Patrimonial para que valores decimais residuais do banco (como `-0.0001`) sejam exibidos sempre como **`R$ 0`** em vez de `R$ (0)`.
5. **Ajuste de Rótulo:** Alterar o texto `"Fonte Fato:"` no rodapé para **`Fonte dos Dados:`** ou **`Tabela Fato:`**.

Agradecemos a colaboração e permanecemos à disposição para eventuais esclarecimentos.
```

---

============================================================

## 📌 TESTE QA — DRE (ID: `86e1xkate`)

**Total comments:** 3

### 👤 Alex Biudes

```text
Prezado Diego, boa tarde.

Complementando o relatório de validação das subtelas de DRE anexado anteriormente, registramos abaixo o contexto exato de filtros e parâmetros utilizados na extração dos dados de ground-truth no BigQuery:

🎯 **Contexto de Filtros Utilizados nos Testes:**
- **Empresa:** Haikar Veículos Ltda (Matriz)
- **CNPJ:** `00066871000108`
- **Filtro de Período (Ano Atual):** Janeiro/2026 a Junho/2026 (Meses 01 a 06)
- **Filtro de Período (Ano Anterior / LY):** Janeiro/2025 a Junho/2025 (Meses 01 a 06)

*Nota: Na base de dados para 2026, os registros atualmente vão até o mês 05, portanto os resultados acumulados refletem o YTD até Maio/2026, enquanto para 2025 contemplam até Junho.*

Atenciosamente,
```

---
### 👤 Alex Biudes

```text
Prezado Diego, boa tarde.

Realizamos a validação completa de dados (cruzamento BQ vs Power BI) para todas as subtelas do módulo DRE na empresa Haikar Matriz (00066871000108). 

Anexamos a este comentário o arquivo **Relatorio_QA_DRE_Consolidado.md** contendo a matriz completa de valores de ground-truth para:
1. **DRE_expand, DRE BenchMk e DRE_expand_Benchmk** (Valores mensais de Receita Líquida, Custos, Despesas Operacionais e Resultado Operacional para 2026 vs 2025 e saldos de balancete).
2. **TESTES_DRE** (EBITDA, EBITDA Acumulado, Depreciação, Depreciação Acumulada e Despesas Operacionais EBIT).
3. **DRE TRI** (Agregações trimestrais para Q1 2026 e Q2 2026 YTD).
4. **DRE_AH** (Waterfall de desvios absolutos e percentuais mensais).

A consistência de dados do banco de dados (BigQuery) foi homologada e está 100% correta. Aguardamos apenas as correções de layout e totais visuais reportadas anteriormente na DRE Mãe.

Atenciosamente,
```

---
### 👤 Alex Biudes

```text
Prezado Diego, boa tarde.

Realizamos a validação completa dos dados no BigQuery e a comparação estrutural com as telas de homologação do **DRE V1** (prints anexados). A consistência de saldos no banco de dados está 100% correta.

No entanto, para finalizar a homologação técnica da tela, identificamos alguns pontos de ajuste crítico na estrutura de visualização e cálculo de totais. Segue o detalhamento:

1. **Mapeamento e Divergência de Valores no Grupo `(-) Despesas Gerais`:**
   * **O que ocorre:** A linha pai `(-) Despesas Gerais` está exibindo o valor líquido de *Outras Receitas e Despesas Operacionais* (`Outras receitas operacionais` - `Outras despesas operacionais`) em vez de somar as contas filhas reais de despesas (como comerciais, administrativas, salários, ocupação, depreciação, etc.).
   * **Exemplo 1 (Consolidado Jan-Mar/2026):** Exibe `1.830.824,77` para `Despesas Gerais`. Porém, apenas a linha filha `Despesas Comerciais` exibe `6.216.178,47`. Esse total de `1.830.824,77` corresponde exatamente a `2.802.898,72` (Outras Receitas) - `972.073,95` (Outras Despesas).
   * **Exemplo 2 (Matriz Jan-Jun/2026):** Exibe `2.504.141,93` para `Despesas Gerais`. Esse valor corresponde exatamente ao líquido de `Outras Receitas Operacionais` (`3.056.962,02`) e `Outras Despesas Operacionais` (`-552.820,09`), ignorando os mais de `8.8 milhões` de despesas comerciais e salários que deveriam somar na conta pai.
   * **Ajuste:** Vincular a linha pai `(-) Despesas Gerais` para agregar corretamente a soma de todas as despesas que estão listadas sob ela.

2. **Erro de Soma de Valores Absolutos em Linhas Pai:**
   * **Resultado Financeiro:** A linha pai exibe `9.562.920,79` no Total do Período (Consolidado), somando os valores absolutos de `Receitas Financeiras` (`2.531.688,33`) e `Despesas Financeiras` (`7.031.232,46`) em vez de subtrair/netar (`2.53M - 7.03M = -4.50M`).
   * **Outras Receitas/Despesas:** A linha pai exibe `3.774.972,67` no Total do Período (Consolidado), somando os valores absolutos de `Outras Receitas` (`2.802.898,72`) e `Outras Despesas` (`972.073,95`) em vez de subtrair/netar (`2.80M - 0.97M = 1.83M`).
   * *Nota: O LAIR calcula corretamente por trás usando os valores líquidos, o bug é puramente visual na exibição dessas duas linhas pai.*

3. **Incoerência de Filtro de Período na UI:**
   * O seletor de datas no topo direito da tela (print 1) exibe `01/01/2028 a ...`, enquanto o card de contexto diz `01/01/2026 a ...` e as colunas da tabela exibem meses de 2026.

4. **Nomes Técnicos Expostos no Rodapé:**
   * Favor remover ou substituir as informações de depuração do rodapé: `Fonte Fato: "bi-performance.BI_QA.mart_dre_mensal"` e `Dimensão Estrutura: dim_dre_estrutura (CTE Fallback)`. Recomendamos simplificar para "Fonte: Balancete Gerencial".

5. **Correção Ortográfica:**
   * Ajustar a conta `Despesas com Alugueis` para **`Despesas com Aluguéis`** (com acento gráfico).

Permanecemos à disposição para alinhar as queries ou bater valores caso necessário.

Atenciosamente,
```

---

============================================================

## 📌 TESTE QA — DRE Assinado (ID: `86e1xkatw`)

**Total comments:** 0


============================================================

## 📌 TESTE QA — DFC (ID: `86e1xkbp9`)

**Total comments:** 0


============================================================
