import os
import json
import re
import unicodedata
import requests

def normalize_name(name):
    if not name:
        return ""
    name = name.lower()
    name = "".join(c for c in unicodedata.normalize('NFD', name) if unicodedata.category(c) != 'Mn')
    return re.sub(r'[\_\-\s]+', ' ', name).strip()

def main():
    if os.path.exists(".env"):
        with open(".env", 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, val = line.split('=', 1)
                    os.environ[key.strip()] = val.strip()

    token = os.environ.get("CLICKUP_API_TOKEN")
    list_id = os.environ.get("CLICKUP_LIST_ID")
    
    headers = {
        "Authorization": token,
        "Content-Type": "application/json"
    }
    
    # Load pages_structure.json
    struct_path = "../Extração geral POWERBI/pages_structure.json"
    with open(struct_path, 'r', encoding='utf-8') as f:
        structure = json.load(f)
        
    # Fetch tasks
    all_tasks = []
    page = 0
    while True:
        url = f"https://api.clickup.com/api/v2/list/{list_id}/task"
        params = {
            "subtasks": "true",
            "include_closed": "true",
            "page": page
        }
        res = requests.get(url, headers=headers, params=params)
        if res.status_code != 200:
            break
        tasks = res.json().get("tasks", [])
        if not tasks:
            break
        all_tasks.extend(tasks)
        if len(tasks) < 100:
            break
        page += 1
        
    parent_tasks = {}
    subtasks_by_parent = {}
    for t in all_tasks:
        t_name = t.get("name", "").strip()
        t_parent = t.get("parent")
        if t_parent is None:
            parent_tasks[normalize_name(t_name)] = t
        else:
            if t_parent not in subtasks_by_parent:
                subtasks_by_parent[t_parent] = []
            subtasks_by_parent[t_parent].append(t)
            
    print("=== Match Debugger ===")
    for item in structure:
        mother = item.get("mother_page")
        subpages = item.get("subpages", [])
        
        mother_norm = normalize_name(mother)
        mother_task = parent_tasks.get(mother_norm)
        
        if mother_task:
            status = mother_task.get("status", {}).get("status", "")
            print(f"Match: '{mother}' -> Task: '{mother_task['name']}' (ID: {mother_task['id']}) | Status: {status}")
            
            # Check subtasks under this parent
            existing = subtasks_by_parent.get(mother_task['id'], [])
            print(f"  Subtasks found under parent:")
            for st in existing:
                print(f"    - Name: '{st['name']}' | Status: {st.get('status', {}).get('status')}")
        else:
            # Let's see if there is a similar parent task name
            pass

if __name__ == "__main__":
    main()
