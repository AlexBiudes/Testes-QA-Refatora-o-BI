import os
import requests
import time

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
    
    all_tasks = []
    page = 0
    print("Buscando todas as tarefas do ClickUp...")
    while True:
        url = f"https://api.clickup.com/api/v2/list/{list_id}/task"
        params = {
            "subtasks": "true",
            "include_closed": "true",
            "page": page
        }
        res = requests.get(url, headers=headers, params=params)
        if res.status_code != 200:
            print("❌ Falha:", res.status_code)
            break
            
        tasks = res.json().get("tasks", [])
        if not tasks:
            break
            
        all_tasks.extend(tasks)
        if len(tasks) < 100:
            break
        page += 1
        time.sleep(0.15)
        
    print(f"Total de tarefas carregadas: {len(all_tasks)}")
    print("=== DRE Tasks in ClickUp ===")
    for t in all_tasks:
        name = t.get("name", "").strip()
        if "DRE" in name:
            print(f"Name: {name:<50} | ID: {t.get('id')}")

if __name__ == "__main__":
    main()
