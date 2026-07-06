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

def upload_attachment(task_id, file_path, filename, token):
    headers = {
        "Authorization": token
    }
    url = f"https://api.clickup.com/api/v2/task/{task_id}/attachment"
    
    with open(file_path, "rb") as f:
        files = {
            "attachment": (filename, f, "image/png")
        }
        res = requests.post(url, headers=headers, files=files)
        
    if res.status_code in (200, 201):
        return True, res.json().get("url")
    else:
        return False, f"HTTP {res.status_code}: {res.text}"

def main():
    load_env()
    token = os.environ.get("CLICKUP_API_TOKEN")
    task_id = "86e1xkcbc"
    
    if not token:
        print("❌ Erro: CLICKUP_API_TOKEN não encontrado")
        return
        
    headers = {
        "Authorization": token,
        "Content-Type": "application/json"
    }
    
    # 1. Path of prints to upload
    brain_dir = "C:\\Users\\alex.biudes\\.gemini\\antigravity-ide\\brain\\5d8fe6b7-b294-4d8a-9e4c-5dc7db6be204"
    image_files = [
        ("media__1782386986873.png", "BP_Haikar_Matriz_Jan_Mar_2026.png"),
        ("media__1782386989199.png", "BP_Haikar_Matriz_Jan_Mar_2026_dup.png"),
        ("media__1782386991459.png", "BP_Haikar_TodasFiliais_Jan_Mar_2026.png"),
        ("media__1782386994159.png", "BP_Haikar_Consolidado_Jan_Fev_2026.png"),
        ("media__1782386998380.png", "BP_Haikar_Consolidado_TodasFiliais_Jan_Fev_2026.png")
    ]
    
    uploaded_urls = []
    print("Iniciando upload de prints no ClickUp...")
    for old_name, new_name in image_files:
        full_path = os.path.join(brain_dir, old_name)
        if os.path.exists(full_path):
            ok, url = upload_attachment(task_id, full_path, new_name, token)
            if ok:
                print(f"  ✅ Upload concluído: {new_name}")
                uploaded_urls.append((new_name, url))
            else:
                print(f"  ❌ Falha no upload de {new_name}: {url}")
        else:
            print(f"  ⚠️ Arquivo não encontrado: {full_path}")
            
    # 2. Prepare the markdown comment text (summarized, cordial and professional)
    comment_text = """Prezado Diego, boa tarde.

Realizamos a validação dos dados no BigQuery e o cruzamento com as telas de homologação do **Balanço Patrimonial V1** (prints anexados). A consistência de saldos no banco de dados está aprovada.

Para finalizar a homologação, solicitamos o ajuste dos seguintes pontos visuais na tela:

1. **Exibição de Sinais no Passivo:** Na tabela de **Passivo Circulante**, os valores de *Obrigações Sociais e Fiscais*, *Empréstimos e Financiamentos* e *Outros Passivos Circulantes* estão sendo exibidos como negativos (em vermelho e com parênteses). O mesmo ocorre no **Exigível a Longo Prazo** (Passivo Não Circulante). Favor ajustar para **valores positivos**, de modo a manter a consistência matemática com os totalizadores.
2. **Correção Ortográfica:** Ajustar a rubrica `Lucros/Prejuizos Acumulados` para **`Lucros/Prejuízos Acumulados`** (com acento).
3. **Símbolo Monetário:** Corrigir o símbolo no card de Diferença Patrimonial de `RS` para **`R$`** (ex: `R$ 0` ou `R$ (0)`).
4. **Tratamento de Arredondamento:** Tratar o valor no card de Diferença Patrimonial para que valores decimais residuais do banco (como `-0.0001`) sejam exibidos sempre como **`R$ 0`** em vez de `R$ (0)`.
5. **Ajuste de Rótulo:** Alterar o texto `"Fonte Fato:"` no rodapé para **`Fonte dos Dados:`** ou **`Tabela Fato:`**.

Agradecemos a colaboração e permanecemos à disposição para eventuais esclarecimentos.

Atenciosamente,"""

    # 3. Post cordial comment
    print("Postando comentário cordial no ClickUp...")
    comment_url = f"https://api.clickup.com/api/v2/task/{task_id}/comment"
    payload = {
        "comment_text": comment_text
    }
    comment_res = requests.post(comment_url, json=payload, headers=headers)
    if comment_res.status_code in (200, 201):
        print("✅ Comentário cordial postado com sucesso no ClickUp!")
    else:
        print(f"❌ Falha ao postar comentário: HTTP {comment_res.status_code} - {comment_res.text}")

if __name__ == "__main__":
    main()
