import os
import requests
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
    task_id = "86e1xkcbc"
    
    headers = {
        "Authorization": token,
        "Content-Type": "application/json"
    }
    
    # Post a test comment
    url = f"https://api.clickup.com/api/v2/task/{task_id}/comment"
    payload = {
        "comment_text": "Este é um teste temporário"
    }
    res = requests.post(url, json=payload, headers=headers)
    print("POST Status:", res.status_code)
    print("POST Response:", json.dumps(res.json(), indent=2))
    
    comment_id = res.json().get("id")
    if comment_id:
        # Delete it
        del_url = f"https://api.clickup.com/api/v2/comment/{comment_id}"
        del_res = requests.delete(del_url, headers=headers)
        print("DELETE Status:", del_res.status_code)

if __name__ == "__main__":
    main()
