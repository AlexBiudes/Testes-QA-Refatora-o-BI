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

def upload_attachment(task_id, file_path, filename, token):
    headers = {
        "Authorization": token
    }
    url = f"https://api.clickup.com/api/v2/task/{task_id}/attachment"
    
    with open(file_path, "rb") as f:
        files = {
            "attachment": (filename, f, "text/markdown")
        }
        res = requests.post(url, headers=headers, files=files)
        
    if res.status_code in (200, 201):
        return True, res.json().get("url")
    else:
        return False, f"HTTP {res.status_code}: {res.text}"

def main():
    load_env()
    token = os.environ.get("CLICKUP_API_TOKEN")
    task_id = "86e1xkate" # ClickUp Task for TESTE QA — DRE
    
    if not token:
        print("❌ Erro: CLICKUP_API_TOKEN não encontrado")
        return
        
    headers = {
        "Authorization": token,
        "Content-Type": "application/json"
    }
    
    # 1. Path of the walkthrough.md report
    report_path = "C:\\Users\\alex.biudes\\.gemini\\antigravity-ide\\brain\\eb7f3236-9e62-4610-bdb6-6d2922127f56\\walkthrough.md"
    filename = "Relatorio_QA_DRE_Consolidado.md"
    
    if os.path.exists(report_path):
        print(f"Subindo relatório de QA '{filename}' para a tarefa {task_id}...")
        ok, url = upload_attachment(task_id, report_path, filename, token)
        if ok:
            print(f"  ✅ Upload concluído: {url}")
        else:
            print(f"  ❌ Falha no upload: {url}")
    else:
        print(f"  ⚠️ Relatório não encontrado no caminho: {report_path}")
        return

    # 2. Post a comment indicating validation completion
    comment_text = """Prezado Diego, boa tarde.

Realizamos a validação completa de dados (cruzamento BQ vs Power BI) para todas as subtelas do módulo DRE na empresa Haikar Matriz (00066871000108). 

Anexamos a este comentário o arquivo **Relatorio_QA_DRE_Consolidado.md** contendo a matriz completa de valores de ground-truth para:
1. **DRE_expand, DRE BenchMk e DRE_expand_Benchmk** (Valores mensais de Receita Líquida, Custos, Despesas Operacionais e Resultado Operacional para 2026 vs 2025 e saldos de balancete).
2. **TESTES_DRE** (EBITDA, EBITDA Acumulado, Depreciação, Depreciação Acumulada e Despesas Operacionais EBIT).
3. **DRE TRI** (Agregações trimestrais para Q1 2026 e Q2 2026 YTD).
4. **DRE_AH** (Waterfall de desvios absolutos e percentuais mensais).

A consistência de dados do banco de dados (BigQuery) foi homologada e está 100% correta. Aguardamos apenas as correções de layout e totais visuais reportadas anteriormente na DRE Mãe.

Atenciosamente,"""

    print("Postando comentário de conclusão de QA da DRE...")
    comment_url = f"https://api.clickup.com/api/v2/task/{task_id}/comment"
    payload = {
        "comment_text": comment_text
    }
    comment_res = requests.post(comment_url, json=payload, headers=headers)
    if comment_res.status_code in (200, 201):
        print("✅ Comentário de conclusão postado no ClickUp!")
    else:
        print(f"❌ Falha ao postar comentário: HTTP {comment_res.status_code} - {comment_res.text}")

if __name__ == "__main__":
    main()
