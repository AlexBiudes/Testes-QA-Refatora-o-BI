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
    task_id = "86e1xkate" # ClickUp Task for TESTE QA — DRE
    
    if not token:
        print("❌ Erro: CLICKUP_API_TOKEN não encontrado")
        return
        
    headers = {
        "Authorization": token,
        "Content-Type": "application/json"
    }
    
    comment_text = """Prezado Diego, boa tarde.

Complementando o relatório de validação das subtelas de DRE anexado anteriormente, registramos abaixo o contexto exato de filtros e parâmetros utilizados na extração dos dados de ground-truth no BigQuery:

🎯 **Contexto de Filtros Utilizados nos Testes:**
- **Empresa:** Haikar Veículos Ltda (Matriz)
- **CNPJ:** `00066871000108`
- **Filtro de Período (Ano Atual):** Janeiro/2026 a Junho/2026 (Meses 01 a 06)
- **Filtro de Período (Ano Anterior / LY):** Janeiro/2025 a Junho/2025 (Meses 01 a 06)

*Nota: Na base de dados para 2026, os registros atualmente vão até o mês 05, portanto os resultados acumulados refletem o YTD até Maio/2026, enquanto para 2025 contemplam até Junho.*

Atenciosamente,"""

    print("Postando contexto de filtros no ClickUp...")
    comment_url = f"https://api.clickup.com/api/v2/task/{task_id}/comment"
    payload = {
        "comment_text": comment_text
    }
    comment_res = requests.post(comment_url, json=payload, headers=headers)
    if comment_res.status_code in (200, 201):
        print("✅ Comentário com contexto de filtros postado com sucesso no ClickUp!")
    else:
        print(f"❌ Falha ao postar comentário: HTTP {comment_res.status_code} - {comment_res.text}")

if __name__ == "__main__":
    main()
