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
    task_id = "86e1xkcbc"
    
    if not token:
        print("❌ Erro: CLICKUP_API_TOKEN não encontrado no arquivo .env")
        return
        
    headers = {
        "Authorization": token,
        "Content-Type": "application/json"
    }
    
    # 1. Fetch comments of the task
    url = f"https://api.clickup.com/api/v2/task/{task_id}/comment"
    res = requests.get(url, headers=headers)
    if res.status_code != 200:
        print(f"❌ Falha ao buscar comentários: HTTP {res.status_code}")
        return
        
    comments = res.json().get("comments", [])
    print(f"Encontrados {len(comments)} comentários.")
    
    # 2. Find comments created by our script (containing "Diego" or "homologação técnica")
    deleted_any = False
    for c in comments:
        c_id = c.get("id")
        c_text = c.get("comment_text", "")
        if "Diego" in c_text and "homologação técnica" in c_text:
            print(f"Lixeira: Tentando deletar comentário {c_id}...")
            del_url = f"https://api.clickup.com/api/v2/comment/{c_id}"
            del_res = requests.delete(del_url, headers=headers)
            if del_res.status_code in (200, 204):
                print(f"✅ Comentário {c_id} deletado com sucesso!")
                deleted_any = True
            else:
                print(f"❌ Falha ao deletar comentário {c_id}: HTTP {del_res.status_code} - {del_res.text}")
                
    if not deleted_any:
        print("Nenhum comentário correspondente encontrado.")

if __name__ == "__main__":
    main()
