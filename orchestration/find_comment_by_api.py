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
    
    # Try different query parameters
    urls = [
        f"https://api.clickup.com/api/v2/task/{task_id}/comment",
        f"https://api.clickup.com/api/v2/task/{task_id}/comment?custom_task_ids=true",
        f"https://api.clickup.com/api/v2/task/{task_id}/comment?custom_task_ids=false"
    ]
    
    for url in urls:
        res = requests.get(url, headers=headers)
        print(f"URL: {url}")
        print("Status:", res.status_code)
        comments = res.json().get("comments", [])
        print("Number of comments:", len(comments))
        if comments:
            print("Comments:", json.dumps(comments, indent=2))
        print("-" * 50)

if __name__ == "__main__":
    main()
