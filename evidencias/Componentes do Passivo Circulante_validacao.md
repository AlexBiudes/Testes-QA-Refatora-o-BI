# Relatório de Validação de QA — Componentes do Passivo Circulante (Grupo Haikar)

Este relatório documenta a validação dos valores de **Passivo Circulante** para o **Grupo Haikar** (Janeiro de 2026), investigando a consistência dos saldos entre a métrica agregadora (`BL_PASSCIR_soma`) e a soma dos seus componentes individuais.

---

## 🔍 1. O Problema Investigado

Durante a validação inicial dos dados brutos no BigQuery (`bi-performance.BI_QA.VIZ_BALANCETE_AUTO_BI_NEW`), identificou-se uma aparente divergência matemática ao somar diretamente os componentes de `BL_PASSCIR_*` em relação ao totalizador `BL_PASSCIR_soma`.

### Exemplo (Jan/2026 - Grupo Haikar consolidado):
*   **`BL_PASSCIR_soma` (Totalizador):** `-76.746.658,98`
*   **Soma direta dos componentes (com sinal do banco):** `-8.284.942,66`
*   **Diferença aparente:** `68.461.716,32`

---

## 💡 2. Causa Raiz Diagnosticada

A divergência decorre da representação dos sinais de saldo (débito vs. crédito) no banco de dados brutos e na forma como o Power BI e o Portal Web aplicam as regras de exibição (fórmulas DAX/Multiplicadores):

1.  No banco de dados, a conta de **Fornecedores** (`BL_PASSCIR_Fornecedores`) é gravada como valor **negativo** (saldo credor).
2.  Os demais componentes (como *Empréstimos e Financiamentos, Débitos Diversos, Obrigações Trabalhistas, Tributárias e Outras Contas a Pagar*) são gravados no banco como valores **positivos** ou têm seus sinais invertidos.
3.  Nas regras de negócio oficiais (DAX), todas as subcontas do passivo circulante são convertidas em valores **positivos (absolutos)** para exibição visual no dashboard (ex: utilizando `ABS` ou `v * -1` caso menor que 0).
4.  O totalizador `BL_PASSCIR_soma` é gravado no banco como o saldo credor total líquido (negativo).

Ao somar o **valor absoluto** de todos os componentes, o total bate com precisão cirúrgica de 100% com o valor absoluto do totalizador.

---

## 📊 3. Demonstração de Paridade (Jan/2026)

### Caso de Exemplo: `HAIKAR VEICULOS LTDA` (CNPJ: `00066871000108`)

| Descrição do Componente no BQ | Valor Bruto no Banco | Valor Absoluto (Exibição UI) |
| :--- | :---: | :---: |
| `BL_PASSCIR_Fornecedores` | `-33.759.016,51` | `33.759.016,51` |
| `BL_PASSCIR_Emprestimos_Financiamentos` | `11.306.655,08` | `11.306.655,08` |
| `BL_PASSCIR_Outras_Contas_Pagar` | `4.437.790,12` | `4.437.790,12` |
| `BL_PASSCIR_Obrigacoes_Trabalhistas` | `2.682.299,20` | `2.682.299,20` |
| `BL_PASSCIR_Debitos_Diversos` | `2.671.610,64` | `2.671.610,64` |
| `BL_PASSCIR_Obrigacoes_Tributarias` | `1.253.675,81` | `1.253.675,81` |
| **Soma dos Absolutos (Componentes)** | — | **`56.111.047,36`** |
| **`BL_PASSCIR_soma` (Banco de Dados)** | **`-56.111.047,36`** | **`56.111.047,36`** |
| **Diferença Real** | — | **`0,00`** |

---

## 📈 4. Validação por Empresa do Grupo Haikar (Jan/2026)

Executamos uma rotina de auditoria automatizada em todas as empresas do grupo para garantir que a lógica se aplica de forma consistente:

```
CNPJ            | Empresa                                  | |Soma (Col)|    | Sum |Components| | Diff
--------------------------------------------------------------------------------------------------------------
36774442000302  | Brava Filial 02                          | 100,609.62 | 100,609.62 | 0.00
00066871000108  | HAIKAR VEICULOS LTDA                     | 56,111,047.36 | 56,111,047.36 | -0.00
09534517000135  | Ventura Veiculos LTDA                    | 5,172,116.24 | 5,172,116.24 | 0.00
00066871000299  | Haikar Filial 01                         | 5,959,165.54 | 5,959,165.54 | -0.00
08714253000139  | Ventura Despachante                      | 166,600.79 | 166,600.79 | 0.00
00066871000370  | Haikar Filial 02                         | 2,431,685.68 | 2,431,685.68 | 0.00
10871095000172  | Ventura Corretora                        | 41,360.49 | 41,360.49 | 0.00
10686203000137  | Ventura Intermediacao                    | 5,869.04 | 5,869.04 | 0.00
36774442000132  | Brava Moto                               | 5,446,149.01 | 5,446,149.01 | 0.00
36774442000485  | Brava Filial 03                          | 832,859.21 | 832,859.21 | 0.00
36774442000213  | Brava Filial 01                          | 313,778.36 | 313,778.36 | 0.00
02141477115     | Jose Roberto Ventura da Silva            | 58,255.44 | 58,255.44 | 0.00
41156954000175  | Ventura Ecoturismo                       | 13,212.75 | 13,212.75 | 0.00
43204337000123  | Estacionamento Ventura                   | 12,078.95 | 12,078.95 | 0.00
01208816000178  | Ventura Empreendimentos                  | 81,870.50 | 81,870.50 | 0.00
```

*Nota: A diferença de exatamente `0,00` em todas as empresas valida a integridade referencial dos dados para a tela de Componentes do Passivo Circulante.*

---

## 🎯 5. Conclusão da Validação de Banco de Dados

*   **Status de Integridade dos Dados:** 🟢 **Aprovado (100% de Integridade)**
*   Não há qualquer dado ausente ou desequilíbrio na tabela fatura de balancete para as visões do Passivo.
*   **Próximo Passo:** Para homologar em definitivo a tela no portal web, a equipe deve comparar visualmente os cards do Portal Web com os valores absolutos apresentados no Power BI para o Grupo Haikar (Jan e Fev/2026), validando que a tela web aplica a inversão de sinal (exibição em valores absolutos positivos) conforme as regras documentadas.
