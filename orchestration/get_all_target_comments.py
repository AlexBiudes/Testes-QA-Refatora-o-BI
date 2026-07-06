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
    
    tasks = {
        "86e1xkcbc": "TESTE QA — BP Expandido",
        "86e1xkate": "TESTE QA — DRE",
        "86e1xkatw": "TESTE QA — DRE Assinado",
        "86e1xkbp9": "TESTE QA — DFC"
    }
    
    headers = {
        "Authorization": token,
        "Content-Type": "application/json"
    }
    
    md_lines = ["# ClickUp Comments Details\n"]
    
    for task_id, task_name in tasks.items():
        md_lines.append(f"## 📌 {task_name} (ID: `{task_id}`)\n")
        url = f"https://api.clickup.com/api/v2/task/{task_id}/comment"
        res = requests.get(url, headers=headers)
        if res.status_code == 200:
            comments = res.json().get("comments", [])
            md_lines.append(f"**Total comments:** {len(comments)}\n")
            for c in comments:
                user = c.get("user", {}).get("username", "Unknown")
                date = c.get("date")
                text = c.get("comment_text", "").strip()
                md_lines.append(f"### 👤 {user}\n")
                md_lines.append(f"```text\n{text}\n```\n")
                md_lines.append("---")
        else:
            md_lines.append(f"❌ Failed to fetch: HTTP {res.status_code} - {res.text}\n")
        md_lines.append("\n" + "=" * 60 + "\n")
        
    with open("clickup_comments_details.md", "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines))
        
    print("Done! Comments written to clickup_comments_details.md")

if __name__ == "__main__":
    main()
