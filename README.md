# Projeto de Testes QA — Homologação da Plataforma Analytics

Este diretório contém a estrutura, roteiros e ferramentas para a validação de qualidade (QA) do portal web desenvolvido a partir da migração e mapeamento do relatório Power BI (`apresentacao_clientes_BI_V2.pbix`).

---

## 📂 Estrutura de Pastas e Arquivos

*   `README.md` — Este documento de instruções e guia de processos.
*   `qa_tracker.md` — Painel central em Markdown para acompanhamento do status de testes de cada página.
*   `roteiros_qa/` — Contém os roteiros e checklists específicos gerados para cada página do relatório.
*   `evidencias/` — Pasta para que a equipe de testes salve capturas de tela (screenshots), vídeos e relatórios de discrepâncias. Deve ser organizada por subpastas com o nome de cada página (Ex: `evidencias/Rentabilidade/`).
*   `.env` — Arquivo de variáveis de ambiente com o token de conexão do ClickUp.

---

## 🛠️ Scripts de Automação

Na pasta raiz, temos dois scripts utilitários:

### 1. Gerador de Roteiros Locais (`generate_checklists_local.py`)
Lê os arquivos de mapeamento técnico da pasta vizinha `Extração geral POWERBI/mapeamentos/` e gera automaticamente os checklists estruturados para a pasta `roteiros_qa/`.
*   **Como executar:**
    ```bash
    python generate_checklists_local.py
    ```

### 2. Sincronizador ClickUp (`sync_qa_clickup.py`)
Interface com o ClickUp para mapear as tarefas principais na coluna "testes homologação" e criar as respectivas subtarefas de teste, anexando o roteiro MD correspondente.
*   *Nota: Por questões de segurança, sempre rode em modo simulado antes de aplicar alterações.*
*   **Como testar (Dry Run):**
    ```bash
    python sync_qa_clickup.py --dry-run
    ```
*   **Como atualizar descrições existentes:**
    ```bash
    python sync_qa_clickup.py --update
    ```

---

## 📝 Diretrizes de Validação de QA

A equipe de testes deve inspecionar cada tela de acordo com os seguintes critérios básicos:

1.  **Ortografia e Textos:** Revisar todos os títulos, rótulos (labels), tooltips, e cabeçalhos de tabelas.
2.  **Layout e Responsividade:** Garantir que os elementos gráficos estão alinhados, que não há sobreposição de textos e que a tela se ajusta a diferentes resoluções.
3.  **Comportamento Funcional:** Testar a navegação de botões, filtros de empresa e datas.
4.  **Consistência de Dados:** Validar se os valores de KPIs e tabelas no portal web (conectados ao BigQuery) condizem com as métricas originais documentadas.
