import os
import requests
import time
import json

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
    
    # Save a clean markdown list of tasks grouped by status or parent
    output_lines = []
    output_lines.append("# ClickUp Tasks Summary\n")
    output_lines.append(f"Total tasks: {len(all_tasks)}\n")
    
    # Group by parent and list subtasks
    parents = {}
    standalone = []
    
    for t in all_tasks:
        parent_info = t.get("parent")
        if parent_info:
            p_id = parent_info
            if p_id not in parents:
                parents[p_id] = []
            parents[p_id].append(t)
        else:
            standalone.append(t)
            
    # Write standalone tasks and their subtasks
    output_lines.append("## Parent Tasks and Subtasks\n")
    
    # Create lookup map for parent tasks
    standalone_map = {t["id"]: t for t in standalone}
    
    for t in standalone:
        status_name = t.get("status", {}).get("status", "No Status")
        output_lines.append(f"### 📋 **{t.get('name')}** (Status: `{status_name}`, ID: `{t.get('id')}`)")
        subtasks = parents.get(t["id"], [])
        if subtasks:
            output_lines.append("Subtasks:")
            for st in subtasks:
                st_status = st.get("status", {}).get("status", "No Status")
                output_lines.append(f"- ├─ **{st.get('name')}** (Status: `{st_status}`, ID: `{st.get('id')}`)")
        output_lines.append("")
        
    # Any subtasks whose parent is not in standalone list
    orphan_parents = [p_id for p_id in parents if p_id not in standalone_map]
    if orphan_parents:
        output_lines.append("## Subtasks with external/missing parents\n")
        for p_id in orphan_parents:
            output_lines.append(f"### Parent ID: `{p_id}`")
            for st in parents[p_id]:
                st_status = st.get("status", {}).get("status", "No Status")
                output_lines.append(f"- **{st.get('name')}** (Status: `{st_status}`, ID: `{st.get('id')}`)")
            output_lines.append("")
            
    with open("clickup_tasks_summary.md", "w", encoding="utf-8") as f:
        f.write("\n".join(output_lines))
        
    print("Done! Summary written to clickup_tasks_summary.md")

if __name__ == "__main__":
    main()
