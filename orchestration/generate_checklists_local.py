import os
import json
import re
import unicodedata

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
        objective = "Objetivo não especificado no mapeamento."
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

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Path to sister directory
    extraction_dir = os.path.abspath(os.path.join(script_dir, "..", "..", "Extração geral POWERBI"))
    mapeamentos_dir = os.path.join(extraction_dir, "mapeamentos")
    struct_path = os.path.join(extraction_dir, "pages_structure.json")
    
    if not os.path.exists(struct_path):
        print(f"❌ Erro: {struct_path} não encontrado.")
        return
        
    with open(struct_path, 'r', encoding='utf-8') as f:
        structure = json.load(f)
        
    roteiros_dir = os.path.join(script_dir, "roteiros_qa")
    os.makedirs(roteiros_dir, exist_ok=True)
    
    # Create evidence directories skeleton (only directories, empty)
    evidencias_dir = os.path.join(script_dir, "..", "evidencias")
    os.makedirs(evidencias_dir, exist_ok=True)
    
    print("Iniciando a geração dos roteiros de QA locais...")
    generated_count = 0
    for item in structure:
        mother = item.get("mother_page")
        subpages = item.get("subpages", [])
        
        for page_name in [mother] + subpages:
            checklist = generate_custom_qa_checklist(page_name, mapeamentos_dir)
            
            # Create a safe filename
            safe_name = page_name.replace('/', '_').replace('\\', '_')
            file_path = os.path.join(roteiros_dir, f"{safe_name}.md")
            
            # Write checklist
            with open(file_path, 'w', encoding='utf-8') as out:
                out.write(checklist)
                
            # Create corresponding evidences folder skeleton
            page_evidencias_dir = os.path.join(evidencias_dir, safe_name)
            os.makedirs(page_evidencias_dir, exist_ok=True)
            
            generated_count += 1
            
    print(f"✅ Concluído! Gerados {generated_count} roteiros na pasta 'roteiros_qa' e criados esqueletos em 'evidencias'.")

if __name__ == "__main__":
    main()
