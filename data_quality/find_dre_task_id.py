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
    
    url = f"https://api.clickup.com/api/v2/list/{list_id}/task"
    params = {
        "subtasks": "true",
        "include_closed": "true"
    }
    res = requests.get(url, headers=headers, params=params)
    if res.status_code != 200:
        print("❌ Falha:", res.status_code)
        return
        
    tasks = res.json().get("tasks", [])
    print("=== DRE Tasks in ClickUp ===")
    for t in tasks:
        name = t.get("name", "").strip()
        if "DRE" in name:
            print(f"Name: {name:<40} | ID: {t.get('id')}")

if __name__ == "__main__":
    main()
