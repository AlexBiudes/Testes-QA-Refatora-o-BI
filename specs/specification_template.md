# Especificação Técnica (SDD) — [Nome da Funcionalidade]

## 1. Objetivo de Negócio
[Descreva o problema de negócio ou de engenharia que esta alteração resolve.]

## 2. Escopo Técnico e Requisitos
* **Interface / Frontend:** [Descreva o comportamento visual, caso aplique.]
* **Analytics / Query:** [Descreva as consultas ao BigQuery, tabelas afetadas e volumetria esperada.]
* **Camada de Cache:** [Como esses dados serão cacheados/consumidos via Supabase/Redis?]

## 3. Diretrizes de FinOps (Controle de Custo)
* **Particionamento:** [Quais filtros de período serão aplicados na extração?]
* **Varredura Estimada:** [Qual a volumetria aproximada em GB/TB de consulta no BQ?]

## 4. Plano de Data Quality e Testes
* **Regras de Negócio a Validar:** [Quais consistências matemáticas serão testadas?]
* **Script de DQ correspondente:** `data_quality/[nome_do_script].py`
