import os
import requests

def load_env(env_path=".env"):
    if os.path.exists(env_path):
        with open(env_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, val = line.split('=', 1)
                    os.environ[key.strip()] = val.strip()

def main():
    load_env()
    token = os.environ.get("CLICKUP_API_TOKEN")
    list_id = os.environ.get("CLICKUP_LIST_ID")
    
    if not token or not list_id:
        print("❌ Erro: CLICKUP_API_TOKEN ou CLICKUP_LIST_ID não encontrados no arquivo .env")
        return
        
    headers = {
        "Authorization": token,
        "Content-Type": "application/json"
    }
    
    # 1. Fetch all tasks to find the task ID for "TESTE QA — BP Expandido"
    print("Buscando tarefas no ClickUp...")
    url = f"https://api.clickup.com/api/v2/list/{list_id}/task"
    params = {
        "subtasks": "true",
        "include_closed": "true"
    }
    res = requests.get(url, headers=headers, params=params)
    if res.status_code != 200:
        print(f"❌ Falha ao buscar tarefas: HTTP {res.status_code}")
        return
        
    tasks = res.json().get("tasks", [])
    target_task = None
    for t in tasks:
        name = t.get("name", "").strip()
        if "TESTE QA — BP Expandido" in name or name == "TESTE QA — BP Expandido":
            target_task = t
            break
            
    if not target_task:
        # Try a broader search
        for t in tasks:
            name = t.get("name", "").strip()
            if "BP Expandido" in name:
                target_task = t
                break
                
    if not target_task:
        print("❌ Não foi possível encontrar a tarefa 'TESTE QA — BP Expandido' no ClickUp.")
        return
        
    task_id = target_task["id"]
    task_name = target_task["name"]
    print(f"✅ Encontrada tarefa: '{task_name}' (ID: {task_id})")
    
    # 2. Define the comment content
    comment_text = """**Fala, Diego! Tudo bem?** 

Finalizamos a homologação técnica completa do card de testes do **BP Expandido** (incluindo a auditoria de dados no BigQuery e a revisão do layout/sinais com base nas telas reais da homologação). 

Todos os pontos do roteiro de testes (tabelas, amarrações e regras de negócio) foram validados! Encontramos alguns pontos de ajuste no front-end para você corrigir e podermos encerrar a homologação 100%. Segue o detalhamento:

---

### 🟢 1. Validação de Dados (BigQuery vs. Tela) — OK
Rodamos a auditoria direta no BigQuery para a empresa **Grafigel Embalagens Ltda** (Dezembro/2023) e os saldos totais e contas batem perfeitamente. A integridade referencial dos dados está aprovada!

---

### ⚠️ 2. Pontos de Correção Visual (UI/UX, Sinais e Ortografia)

#### A. Inconsistência Crítica de Sinais no Passivo (Cálculo e Exibição)
*   **O que está acontecendo:** Na tabela de **Passivo Circulante**, os valores de *Obrigações Sociais e Fiscais*, *Empréstimos e Financiamentos* e *Outros Passivos Circulantes* estão sendo exibidos **em vermelho e entre parênteses `( )`** (valores negativos). No entanto, o item *Fornecedores* e o totalizador *Passivo Circulante* aparecem como positivos. O mesmo ocorre no **Exigível a Longo Prazo** sob o *Passivo Não Circulante*.
*   **Por que está incorreto:** A conta matemática fica incoerente visualmente: `33,7M (Fornecedores) - 3,9M - 11,3M - 7,1M` não soma `56,1M` (que é o total positivo exibido). 
*   **Como corrigir:** No banco de dados brutos (`VIZ_BALANCETE_AUTO_BI_NEW`), a conta de Fornecedores vem negativa e os outros componentes vêm positivos. A aplicação de `-1` geral na query inverteu incorretamente o sinal das contas que já eram positivas no banco. **Exiba todos os componentes do passivo com valor positivo (absoluto)** na tela, já que todos são obrigações que somam para o total positivo do grupo.

#### B. Erro de Ortografia
*   **Ajuste:** Na tabela de Passivo/PL, a rubrica está escrita como `Lucros/Prejuizos Acumulados`.
*   **Correção:** Adicione o acento: **`Lucros/Prejuízos Acumulados`**.

#### C. Símbolo de Moeda Incorreto (Diferença Patrimonial)
*   **Ajuste:** No card de Diferença Patrimonial, o símbolo está como `RS` em vez de `R$`.
*   **Correção:** Ajustar de `RS (0)` ou `RS 0` para **`R$ (0)`** ou **`R$ 0`**.

#### D. Tratamento de "Zero Negativo" `(0)` no Card de Diferença
*   **Ajuste:** Devido a arredondamentos decimais (*float*) no banco, às vezes a diferença patrimonial fica ligeiramente negativa (ex: `-0,0001`), renderizando como `RS (0)`.
*   **Correção:** Aplicar um valor absoluto (`Math.abs` ou `ABS`) ou arredondamento no front-end para exibir sempre **`R$ 0`** limpo.

#### E. Terminologia do Rodapé
*   **Ajuste:** O texto `"Fonte Fato: ..."` soa como tradução literal.
*   **Correção:** Alterar para **`Fonte dos Dados:`** ou **`Tabela Fato:`**.

---

Tudo pronto do lado do banco de dados, Diego! Assim que você ajustar esse comportamento de exibição de sinais e os textos, a tela estará 100% homologada!

Qualquer dúvida nas queries ou se precisar bater algum valor, só me chamar. Valeu!"""

    # 3. Post comment to ClickUp task
    print("Postando comentário na tarefa...")
    comment_url = f"https://api.clickup.com/api/v2/task/{task_id}/comment"
    payload = {
        "comment_text": comment_text
    }
    comment_res = requests.post(comment_url, json=payload, headers=headers)
    if comment_res.status_code in (200, 201):
        print("✅ Comentário postado com sucesso no ClickUp!")
    else:
        print(f"❌ Falha ao postar comentário: HTTP {comment_res.status_code} - {comment_res.text}")

if __name__ == "__main__":
    main()
