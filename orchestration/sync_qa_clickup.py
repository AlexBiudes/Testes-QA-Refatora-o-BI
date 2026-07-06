import os
import json
import re
import time
import requests
import unicodedata
import argparse

def load_env(env_path=".env"):
    if os.path.exists(env_path):
        with open(env_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, val = line.split('=', 1)
                    os.environ[key.strip()] = val.strip()

def normalize_name(name):
    if not name:
        return ""
    name = name.lower()
    name = "".join(c for c in unicodedata.normalize('NFD', name) if unicodedata.category(c) != 'Mn')
    return re.sub(r'[\_\-\s]+', ' ', name).strip()

def find_mapping_file(page_name, mapeamentos_dir):
    if not os.path.exists(mapeamentos_dir):
        return None
    
    def clean_name(s):
        s = s.lower()
        s = "".join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')
        s = re.sub(r'[^a-z0-9]+', ' ', s)
        return " ".join(s.split())

    target = clean_name(page_name)
    for f in os.listdir(mapeamentos_dir):
        if f.endswith(".md"):
            name_without_ext = f[:-3]
            if clean_name(name_without_ext) == target:
                return os.path.join(mapeamentos_dir, f)
    return None

def parse_md_file(file_path):
    if not file_path or not os.path.exists(file_path):
        return None
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    lines = content.split('\n')
    sections = {}
    current_header = None
    current_lines = []
    
    for line in lines:
        if line.startswith('## '):
            if current_header:
                sections[current_header] = '\n'.join(current_lines).strip()
            current_header = line[3:].strip()
            current_lines = []
        else:
            if current_header:
                current_lines.append(line)
    if current_header:
        sections[current_header] = '\n'.join(current_lines).strip()
        
    normalized_sections = {}
    for h, val in sections.items():
        h_clean = re.sub(r'^\d+\.?\s*', '', h).strip().lower()
        normalized_sections[h_clean] = val
    return normalized_sections

def extract_table_rows(section_text):
    if not section_text:
        return []
    rows = []
    for line in section_text.split('\n'):
        line_strip = line.strip()
        if line_strip.startswith('|') and not line_strip.startswith('|---'):
            parts = [p.strip() for p in line_strip.split('|')[1:-1]]
            if not parts or parts[0].lower() in ["id do visual", "medida", "filtro / segmentador", "item power bi", "item pbi", "tabela", "de (tabela origem)", "coluna"]:
                continue
            rows.append(parts)
    return rows

def generate_custom_qa_checklist(page_name, mapeamentos_dir):
    file_path = find_mapping_file(page_name, mapeamentos_dir)
    
    if not file_path:
        objective = "Objetivo não especificado."
        visual_items = ["- [ ] Validar a presença de todos os gráficos e tabelas da tela."]
        filter_items = ["- [ ] Validar os filtros de período e empresa no topo da página."]
        measure_items = ["- [ ] Validar a consistência dos valores dos KPIs e tabelas."]
        bq_items = ["- [ ] Validar as origens de dados da tela no BigQuery."]
    else:
        sections = parse_md_file(file_path)
        if not sections:
            objective = "Objetivo não especificado."
            visual_items = ["- [ ] Validar a presença de todos os gráficos e tabelas da tela."]
            filter_items = ["- [ ] Validar os filtros de período e empresa no topo da página."]
            measure_items = ["- [ ] Validar a consistência dos valores dos KPIs e tabelas."]
            bq_items = ["- [ ] Validar as origens de dados da tela no BigQuery."]
        else:
            objective = sections.get("objetivo analítico da página", "Objetivo não especificado.")
            
            # 1. Visuals
            visuals_text = sections.get("visuais mapeados", "")
            visuals = extract_table_rows(visuals_text)
            visual_items = []
            seen_visuals = set()
            for v in visuals:
                if len(v) < 3:
                    continue
                v_id, v_type, v_title = v[0], v[1], v[2]
                v_title = v_title.strip("'\"")
                if v_title == "Untitled Visual" or v_title == "" or v_title.lower().startswith("visual_"):
                    continue
                item_str = f"- [ ] Módulo/Gráfico: **{v_title}** ({v_type})"
                if item_str not in seen_visuals:
                    seen_visuals.add(item_str)
                    visual_items.append(item_str)
            if not visual_items:
                visual_items = ["- [ ] Validar a presença de todos os módulos e tabelas da tela."]
                
            # 2. Slicers / Filters
            filters_text = sections.get("filtros, segmentadores e interações", sections.get("filtros, slicers e interações", ""))
            filters = extract_table_rows(filters_text)
            filter_items = []
            seen_filters = set()
            for f in filters:
                if len(f) < 2:
                    continue
                f_name, f_field = f[0], f[1]
                f_name = f_name.strip("'\"")
                if f_name == "Untitled Visual" or f_name == "" or f_name.lower().startswith("visual_"):
                    field_name = f_field.split('.')[-1].replace('[', '').replace(']', '')
                    f_name = f"Segmentador de {field_name}"
                item_str = f"- [ ] Filtro: **{f_name}** (Campo: `{f_field}`)"
                if item_str not in seen_filters:
                    seen_filters.add(item_str)
                    filter_items.append(item_str)
            if not filter_items:
                filter_items = ["- [ ] Validar os filtros e segmentadores de dados globais (Empresa, Período)."]
                
            # 3. Measures
            measures_text = sections.get("medidas dax utilizadas", "")
            measures = extract_table_rows(measures_text)
            measure_items = []
            seen_measures = set()
            for m in measures:
                if len(m) < 5:
                    continue
                m_name, m_table, _, _, m_desc = m[0], m[1], m[2], m[3], m[4]
                if m_desc.lower() in ["mapeada via as local.", "mapeada via layout pbix.", ""]:
                    m_desc = "Validar cálculo e exibição do valor."
                item_str = f"- [ ] Métrica: **{m_name}** — *{m_desc}*"
                if item_str not in seen_measures:
                    seen_measures.add(item_str)
                    measure_items.append(item_str)
            if not measure_items:
                measure_items = ["- [ ] Validar as métricas e indicadores de resultado exibidos na tela."]
                
            # 4. BigQuery Mapping
            bq_text = sections.get("mapeamento power bi → bigquery/portal", sections.get("mapeamento power bi -> bigquery/portal", ""))
            bq_mappings = extract_table_rows(bq_text)
            bq_items = []
            seen_bq = set()
            for b in bq_mappings:
                if len(b) < 4:
                    continue
                item, item_type, _, bq_equiv = b[0], b[1], b[2], b[3]
                if item_type.lower() == "tabela":
                    item_str = f"- [ ] Tabela: `{item}` ➔ `{bq_equiv}`"
                    if item_str not in seen_bq:
                        seen_bq.add(item_str)
                        bq_items.append(item_str)
            if not bq_items:
                bq_items = ["- [ ] Validar se as origens de dados no BigQuery estão mapeadas corretamente."]

    # Build description
    checklist = []
    checklist.append(f"# Roteiro de Validação de QA — {page_name}\n")
    checklist.append(f"Esta tarefa detalha os pontos que a equipe de QA deve validar na nova tela do portal em comparação com o Power BI original.\n")
    checklist.append("---")
    checklist.append("## 🌐 1. Critérios Gerais de Validação (Aplica-se a todas as telas)")
    checklist.append("- [ ] **Erros de Ortografia:** Revisar cuidadosamente todos os títulos, rótulos (labels), tooltips, cabeçalhos de tabelas e textos da tela em busca de erros de grafia.")
    checklist.append("- [ ] **Coerência de UX/UI:** Verificar o alinhamento dos elementos, espaçamento, comportamento de botões de navegação globais e conformidade com o guia de estilo.")
    checklist.append("- [ ] **Responsividade:** Garantir que a tela se ajusta corretamente a diferentes resoluções de tela.")
    checklist.append("- [ ] **Estados de Carregamento:** Verificar se a tela apresenta spinners ou skeletons apropriados durante a carga inicial ou troca de filtros, sem quebras de layout.")
    checklist.append("---")
    checklist.append(f"## 🎯 2. Critérios Específicos da Página — {page_name}\n")
    checklist.append(f"### 📋 A. Objetivo da Tela\n{objective}\n")
    
    checklist.append("### 📊 B. Elementos e Gráficos a Validar (Apenas visuais nomeados)")
    checklist.extend(visual_items)
    checklist.append("")
    
    checklist.append("### 🔍 C. Segmentadores e Filtros Específicos")
    checklist.extend(filter_items)
    checklist.append("")
    
    checklist.append("### 📈 D. Regras de Negócio e Métricas Críticas")
    checklist.extend(measure_items)
    checklist.append("")
    
    checklist.append("### 🗄️ E. Validação de Dados (BigQuery)")
    checklist.extend(bq_items)
    
    return '\n'.join(checklist)

def upload_attachment(task_id, file_path, filename, token):
    headers = {
        "Authorization": token
    }
    url = f"https://api.clickup.com/api/v2/task/{task_id}/attachment"
    
    with open(file_path, "rb") as f:
        files = {
            "attachment": (filename, f, "text/markdown")
        }
        res = requests.post(url, headers=headers, files=files)
        
    if res.status_code in (200, 201):
        return True, None
    else:
        return False, f"HTTP {res.status_code}: {res.text}"

def fetch_all_clickup_tasks(list_id, token):
    headers = {
        "Authorization": token,
        "Content-Type": "application/json"
    }
    
    all_tasks = []
    page = 0
    print("Conectando ao ClickUp e buscando todas as tarefas existentes...")
    while True:
        url = f"https://api.clickup.com/api/v2/list/{list_id}/task"
        params = {
            "subtasks": "true",
            "include_closed": "true",
            "page": page
        }
        res = requests.get(url, headers=headers, params=params)
        if res.status_code != 200:
            print(f"❌ Falha ao buscar tarefas (HTTP {res.status_code})")
            break
            
        tasks = res.json().get("tasks", [])
        if not tasks:
            break
            
        all_tasks.extend(tasks)
        print(f"  Página {page + 1}: Carregadas {len(tasks)} tarefas (Total acumulado: {len(all_tasks)})")
        if len(tasks) < 100:
            break
        page += 1
        time.sleep(0.15)
        
    return all_tasks

def main():
    parser = argparse.ArgumentParser(description="ClickUp QA Subtask Creator")
    parser.add_argument("--run", action="store_true", help="Executa as alterações reais no ClickUp (necessita de autorização prévia).")
    parser.add_argument("--update", action="store_true", help="Atualiza a descrição das subtarefas de QA caso já existam.")
    parser.add_argument("--page", type=str, help="Filtra a execução apenas para uma página ou subpágina específica.")
    args = parser.parse_args()

    # Determine execution mode (default to dry-run unless --run is explicitly requested)
    is_dry_run = not args.run

    script_dir = os.path.dirname(os.path.abspath(__file__))
    load_env(os.path.join(script_dir, "..", ".env"))
    token = os.environ.get("CLICKUP_API_TOKEN")
    list_id = os.environ.get("CLICKUP_LIST_ID")
    
    if not token or not list_id:
        print("❌ Erro: CLICKUP_API_TOKEN ou CLICKUP_LIST_ID não encontrados no arquivo .env")
        return
        
    # Path to sister directory
    extraction_dir = os.path.abspath(os.path.join(script_dir, "..", "..", "Extração geral POWERBI"))
    mapeamentos_dir = os.path.join(extraction_dir, "mapeamentos")
    struct_path = os.path.join(extraction_dir, "pages_structure.json")
    
    if not os.path.exists(struct_path):
        print(f"❌ Erro: {struct_path} não encontrado no diretório vizinho.")
        return
        
    with open(struct_path, 'r', encoding='utf-8') as f:
        structure = json.load(f)
        
    # Fetch ClickUp tasks
    clickup_tasks = fetch_all_clickup_tasks(list_id, token)
    
    # Categorize parent and subtasks
    parent_tasks = {}
    subtasks_by_parent = {}
    
    for t in clickup_tasks:
        t_id = t.get("id")
        t_name = t.get("name", "").strip()
        t_parent = t.get("parent")
        
        if t_parent is None:
            parent_tasks[normalize_name(t_name)] = t
        else:
            if t_parent not in subtasks_by_parent:
                subtasks_by_parent[t_parent] = []
            subtasks_by_parent[t_parent].append(t)
            
    print(f"\nMapeamento inicial ClickUp concluído:")
    print(f"  - Tarefas Pai encontradas: {len(parent_tasks)}")
    print(f"  - Grupos de subtarefas: {len(subtasks_by_parent)}")
    
    to_create = []
    to_update = []
    
    for item in structure:
        mother = item.get("mother_page")
        subpages = item.get("subpages", [])
        
        if args.page and normalize_name(mother) != normalize_name(args.page) and not any(normalize_name(sub) == normalize_name(args.page) for sub in subpages):
            continue
            
        mother_task = parent_tasks.get(normalize_name(mother))
        if not mother_task:
            continue
            
        # Filter: only process if parent task is in 'testes homologação' column (case-insensitive)
        mother_status = mother_task.get("status", {}).get("status", "").lower()
        if mother_status != "testes homologação":
            continue
            
        parent_id = mother_task["id"]
        existing_subtasks = subtasks_by_parent.get(parent_id, [])
        
        pages_to_check = [mother] + subpages
        if args.page:
            pages_to_check = [p for p in pages_to_check if normalize_name(p) == normalize_name(args.page)]
            
        for page_name in pages_to_check:
            qa_task_name = f"TESTE QA — {page_name}"
            normalized_qa_name = normalize_name(qa_task_name)
            
            exists = False
            existing_task = None
            for st in existing_subtasks:
                if normalize_name(st["name"]) == normalized_qa_name:
                    exists = True
                    existing_task = st
                    break
                    
            if not exists:
                to_create.append({
                    "parent_id": parent_id,
                    "parent_name": mother_task["name"],
                    "name": qa_task_name,
                    "page_name": page_name
                })
            elif args.update:
                to_update.append({
                    "id": existing_task["id"],
                    "parent_name": mother_task["name"],
                    "name": qa_task_name,
                    "page_name": page_name
                })
                
    print(f"\nTotal de subtarefas de QA a serem criadas: {len(to_create)}")
    print(f"Total de subtarefas de QA a serem atualizadas: {len(to_update)}")
    
    if is_dry_run:
        print("\n=== MODO SIMULAÇÃO (DRY-RUN) ===")
        print("Para aplicar as mudanças no ClickUp, rode com o argumento '--run'.")
        for idx, task in enumerate(to_create, 1):
            print(f"[{idx:03d}] Seria criada: '{task['name']}' sob a tarefa pai '{task['parent_name']}' (ID: {task['parent_id']})")
        for idx, task in enumerate(to_update, 1):
            print(f"[{idx:03d}] Seria atualizada a descrição e enviado o anexo MD para: '{task['name']}' (ID: {task['id']})")
        print("\nNenhuma alteração foi feita no ClickUp.")
        return

    # Process creations
    headers = {
        "Authorization": token,
        "Content-Type": "application/json"
    }
    
    if to_create:
        print("\n🚀 Iniciando a criação das subtarefas no ClickUp...")
        created_count = 0
        failed_count = 0
        
        for idx, task in enumerate(to_create, 1):
            url = f"https://api.clickup.com/api/v2/list/{list_id}/task"
            payload = {
                "name": task["name"],
                "description": "Roteiro de validação anexado como arquivo .md.",
                "parent": task["parent_id"]
            }
            
            print(f"[{idx:03d}/{len(to_create)}] Criando '{task['name']}' sob '{task['parent_name']}'...")
            
            success = False
            created_task_id = None
            for attempt in range(3):
                res = requests.post(url, json=payload, headers=headers)
                if res.status_code in (200, 201):
                    success = True
                    created_task_id = res.json().get("id")
                    break
                elif res.status_code == 429:
                    print("⚠️ Rate limit atingido. Aguardando 5 segundos...")
                    time.sleep(5)
                else:
                    print(f"❌ Erro HTTP {res.status_code}: {res.text}")
                    break
                    
            if success and created_task_id:
                created_count += 1
                print("  ✅ Criada com sucesso! Gerando roteiro e fazendo upload...")
                
                # Write file locally or find local path
                roteiros_dir = os.path.join(script_dir, "roteiros_qa")
                os.makedirs(roteiros_dir, exist_ok=True)
                safe_page_name = task["page_name"].replace('/', '_').replace('\\', '_')
                local_file_path = os.path.join(roteiros_dir, f"{safe_page_name}.md")
                
                # Ensure local file is created/fresh
                desc_content = generate_custom_qa_checklist(task["page_name"], mapeamentos_dir)
                with open(local_file_path, 'w', encoding='utf-8') as f_out:
                    f_out.write(desc_content)
                
                filename = f"Roteiro_QA_{safe_page_name}.md"
                ok_attach, err_attach = upload_attachment(created_task_id, local_file_path, filename, token)
                if ok_attach:
                    print("    ✅ Roteiro de testes anexado no ClickUp!")
                else:
                    print(f"    ❌ Falha ao enviar anexo: {err_attach}")
            else:
                failed_count += 1
                print("  ❌ Falha ao criar no ClickUp.")
                
            time.sleep(0.3)
            
        print(f"\n=== CRIAÇÕES CONCLUÍDAS ===")
        print(f"Criadas com sucesso: {created_count}")
        print(f"Falhas: {failed_count}")

    # Process updates
    if to_update:
        print("\n🚀 Iniciando a atualização das subtarefas no ClickUp...")
        updated_count = 0
        failed_count = 0
        
        for idx, task in enumerate(to_update, 1):
            url = f"https://api.clickup.com/api/v2/task/{task['id']}"
            payload = {
                "description": "Roteiro de validação anexado como arquivo .md."
            }
            
            print(f"[{idx:03d}/{len(to_update)}] Atualizando '{task['name']}' (ID: {task['id']})...")
            
            success = False
            for attempt in range(3):
                res = requests.put(url, json=payload, headers=headers)
                if res.status_code in (200, 201):
                    success = True
                    break
                elif res.status_code == 429:
                    print("⚠️ Rate limit atingido. Aguardando 5 segundos...")
                    time.sleep(5)
                else:
                    print(f"❌ Erro HTTP {res.status_code}: {res.text}")
                    break
                    
            if success:
                updated_count += 1
                print("  ✅ Rótulo de descrição atualizado! Gerando roteiro e fazendo upload...")
                
                roteiros_dir = os.path.join(script_dir, "roteiros_qa")
                os.makedirs(roteiros_dir, exist_ok=True)
                safe_page_name = task["page_name"].replace('/', '_').replace('\\', '_')
                local_file_path = os.path.join(roteiros_dir, f"{safe_page_name}.md")
                
                desc_content = generate_custom_qa_checklist(task["page_name"], mapeamentos_dir)
                with open(local_file_path, 'w', encoding='utf-8') as f_out:
                    f_out.write(desc_content)
                
                filename = f"Roteiro_QA_{safe_page_name}.md"
                ok_attach, err_attach = upload_attachment(task['id'], local_file_path, filename, token)
                if ok_attach:
                    print("    ✅ Roteiro de testes atualizado no ClickUp!")
                else:
                    print(f"    ❌ Falha ao enviar anexo: {err_attach}")
            else:
                failed_count += 1
                print("  ❌ Falha ao atualizar no ClickUp.")
                
            time.sleep(0.3)
            
        print(f"\n=== ATUALIZAÇÕES CONCLUÍDAS ===")
        print(f"Atualizadas com sucesso: {updated_count}")
        print(f"Falhas: {failed_count}")

if __name__ == "__main__":
    main()
