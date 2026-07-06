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
    
    headers = {
        "Authorization": token,
        "Content-Type": "application/json"
    }
    
    # Get subtask details to find parent ID
    url = f"https://api.clickup.com/api/v2/task/{task_id}"
    res = requests.get(url, headers=headers)
    if res.status_code == 200:
        task_data = res.json()
        parent = task_data.get("parent")
        print("Subtask Name:", task_data.get("name"))
        print("Parent ID:", parent)
        
        if parent:
            # Check comments on parent task
            parent_url = f"https://api.clickup.com/api/v2/task/{parent}/comment"
            p_res = requests.get(parent_url, headers=headers)
            print("Parent comments status:", p_res.status_code)
            print("Parent comments:", p_res.json())
    else:
        print("Failed to get subtask details:", res.status_code, res.text)

if __name__ == "__main__":
    main()
