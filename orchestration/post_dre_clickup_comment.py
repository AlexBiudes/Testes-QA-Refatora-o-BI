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
    task_id = "86e1xkate" # ClickUp Task for TESTE QA — DRE
    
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
        ("media__1782392976075.png", "DRE_Consolidado_Top_Jan_Mar_2026.png"),
        ("media__1782393029205.png", "DRE_Consolidado_Bottom_Jan_Mar_2026.png"),
        ("media__1782393033321.png", "DRE_Consolidado_Scroll_Jan_Mar_2026.png"),
        ("media__1782393035358.png", "DRE_Consolidado_Scroll_Duplicate.png"),
        ("media__1782393089908.png", "DRE_HaikarMatriz_Jan_Jun_2026.png")
    ]
    
    uploaded_urls = []
    print("Iniciando upload de prints para DRE no ClickUp...")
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

Realizamos a validação completa dos dados no BigQuery e a comparação estrutural com as telas de homologação do **DRE V1** (prints anexados). A consistência de saldos no banco de dados está 100% correta.

No entanto, para finalizar a homologação técnica da tela, identificamos alguns pontos de ajuste crítico na estrutura de visualização e cálculo de totais. Segue o detalhamento:

1. **Mapeamento e Divergência de Valores no Grupo `(-) Despesas Gerais`:**
   * **O que ocorre:** A linha pai `(-) Despesas Gerais` está exibindo o valor líquido de *Outras Receitas e Despesas Operacionais* (`Outras receitas operacionais` - `Outras despesas operacionais`) em vez de somar as contas filhas reais de despesas (como comerciais, administrativas, salários, ocupação, depreciação, etc.).
   * **Exemplo 1 (Consolidado Jan-Mar/2026):** Exibe `1.830.824,77` para `Despesas Gerais`. Porém, apenas a linha filha `Despesas Comerciais` exibe `6.216.178,47`. Esse total de `1.830.824,77` corresponde exatamente a `2.802.898,72` (Outras Receitas) - `972.073,95` (Outras Despesas).
   * **Exemplo 2 (Matriz Jan-Jun/2026):** Exibe `2.504.141,93` para `Despesas Gerais`. Esse valor corresponde exatamente ao líquido de `Outras Receitas Operacionais` (`3.056.962,02`) e `Outras Despesas Operacionais` (`-552.820,09`), ignorando os mais de `8.8 milhões` de despesas comerciais e salários que deveriam somar na conta pai.
   * **Ajuste:** Vincular a linha pai `(-) Despesas Gerais` para agregar corretamente a soma de todas as despesas que estão listadas sob ela.

2. **Erro de Soma de Valores Absolutos em Linhas Pai:**
   * **Resultado Financeiro:** A linha pai exibe `9.562.920,79` no Total do Período (Consolidado), somando os valores absolutos de `Receitas Financeiras` (`2.531.688,33`) e `Despesas Financeiras` (`7.031.232,46`) em vez de subtrair/netar (`2.53M - 7.03M = -4.50M`).
   * **Outras Receitas/Despesas:** A linha pai exibe `3.774.972,67` no Total do Período (Consolidado), somando os valores absolutos de `Outras Receitas` (`2.802.898,72`) e `Outras Despesas` (`972.073,95`) em vez de subtrair/netar (`2.80M - 0.97M = 1.83M`).
   * *Nota: O LAIR calcula corretamente por trás usando os valores líquidos, o bug é puramente visual na exibição dessas duas linhas pai.*

3. **Incoerência de Filtro de Período na UI:**
   * O seletor de datas no topo direito da tela (print 1) exibe `01/01/2028 a ...`, enquanto o card de contexto diz `01/01/2026 a ...` e as colunas da tabela exibem meses de 2026.

4. **Nomes Técnicos Expostos no Rodapé:**
   * Favor remover ou substituir as informações de depuração do rodapé: `Fonte Fato: "bi-performance.BI_QA.mart_dre_mensal"` e `Dimensão Estrutura: dim_dre_estrutura (CTE Fallback)`. Recomendamos simplificar para "Fonte: Balancete Gerencial".

5. **Correção Ortográfica:**
   * Ajustar a conta `Despesas com Alugueis` para **`Despesas com Aluguéis`** (com acento gráfico).

Permanecemos à disposição para alinhar as queries ou bater valores caso necessário.

Atenciosamente,"""

    # 3. Post comment to ClickUp task
    print("Postando comentário cordial no ClickUp para a DRE...")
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
