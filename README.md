<div align="center">
  <h1>🎬 Netflix Data Engineering Pipeline</h1>
  <p><i>Pipeline ETL com arquitetura Bronze, Silver e Gold para análise de filmes e avaliações.</i></p>

  <p>
    <img src="https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
    <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas" />
    <img src="https://img.shields.io/badge/Apache_Airflow-017CEE?style=for-the-badge&logo=Apache-Airflow&logoColor=white" alt="Airflow" />
    <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker" />
    <img src="https://img.shields.io/badge/Databricks-FF3621?style=for-the-badge&logo=databricks&logoColor=white" alt="Databricks" />
    <img src="https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black" alt="Power BI" />
    <img src="https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white" alt="Jupyter" />
  </p>
</div>

---

## 📖 Sobre o Projeto

Este projeto implementa uma pipeline de dados para processar informações de filmes e avaliações, seguindo uma arquitetura em camadas **Bronze, Silver e Gold**.

O fluxo é orquestrado com **Apache Airflow** em um container **Docker**, processado com **Python/Pandas** e preparado para análise em **Databricks SQL** e visualização em dashboards.

O principal resultado da camada Gold é um ranking de filmes mais bem avaliados, considerando também a quantidade mínima de avaliações para evitar distorções causadas por filmes com poucos votos.

### 🎯 Objetivos Principais

- 🔄 **Orquestração:** Automatizar o fluxo de ingestão, limpeza e geração da camada analítica com Airflow.
- 🧹 **Qualidade de Dados:** Remover duplicados, nulos e avaliações fora da escala válida.
- 🏗️ **Arquitetura em Camadas:** Separar dados crus, dados limpos e dados prontos para análise.
- ⭐ **Métrica Confiável:** Gerar ranking de filmes usando média de avaliação e volume mínimo de votos.
- 📊 **Análise e Visualização:** Consumir a camada Gold no Databricks SQL e preparar insights para dashboards.

---

## 🏗️ Arquitetura do Pipeline

```text
CSV Files
   ↓
Extract - Python/Pandas
   ↓
Bronze Layer - Raw Data
   ↓
Silver Layer - Cleaned and Enriched Data
   ↓
Gold Layer - Business-ready Metrics
   ↓
Databricks SQL
   ↓
Power BI / Dashboards
```

### Camadas de Dados

| Camada | Descrição | Exemplos |
| :--- | :--- | :--- |
| 🥉 **Bronze** | Dados crus, preservando a estrutura original dos arquivos CSV. | `movies.csv`, `ratings_for_additional_users.csv` |
| 🥈 **Silver** | Dados limpos, padronizados e enriquecidos. | `release_year`, `main_genre`, `decade`, `is_multigenre` |
| 🥇 **Gold** | Dados agregados e prontos para análise. | `avg_rating`, `total_votes`, ranking de filmes |

---

## ⚙️ Como a Pipeline Funciona

O Airflow executa a DAG `netflix_data_pipeline` com três tarefas principais:

1. **📥 Extract (`extract.py`)**
   - Lê arquivos CSV da pasta `data/raw`.
   - Copia os arquivos para a camada Bronze em `data/bronze`.

2. **🧹 Silver Transform (`silver_transform.py`)**
   - Lê os dados da camada Bronze.
   - Padroniza nomes de colunas.
   - Remove duplicados e valores nulos.
   - Filtra avaliações inválidas fora da escala `0` a `5`.
   - Cria colunas analíticas:
     - `release_year`
     - `main_genre`
     - `is_multigenre`
     - `decade`

3. **🥇 Gold Transform (`gold_transform.py`)**
   - Une filmes e avaliações.
   - Calcula a média de avaliação por filme.
   - Conta o total de avaliações por filme.
   - Filtra filmes com baixo volume de votos.
   - Gera o arquivo final:

```text
data/gold/best_movies.csv
```

---

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Descrição |
| :--- | :--- |
| <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" width="30" height="30"/> **Python** | Linguagem principal para os scripts de ETL. |
| <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pandas/pandas-original.svg" width="30" height="30"/> **Pandas** | Limpeza, transformação, agregação e manipulação dos dados. |
| <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/docker/docker-original.svg" width="30" height="30"/> **Docker** | Execução isolada do ambiente do Airflow. |
| <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/apache/apache-original.svg" width="30" height="30"/> **Apache Airflow** | Orquestração da pipeline com DAGs e tarefas monitoráveis. |
| <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/jupyter/jupyter-original.svg" width="30" height="30"/> **Jupyter Notebook** | Análise exploratória dos dados processados. |
| 🔴 **Databricks SQL** | Criação de tabela SQL e análise da camada Gold. |
| 🟡 **Power BI** | Camada de visualização e storytelling dos dados. |

---

## 📁 Estrutura do Repositório

```text
netflix/
│
├── 📂 dags/
│   └── netflix_pipeline.py              # DAG do Apache Airflow
│
├── 📂 src/
│   ├── 📂 extract/
│   │   └── extract.py                   # Ingestão dos arquivos para Bronze
│   │
│   └── 📂 transform/
│       ├── silver_transform.py          # Limpeza e enriquecimento dos dados
│       └── gold_transform.py            # Agregações e métricas finais
│
├── 📂 data/
│   ├── 📂 bronze/                       # Dados crus
│   ├── 📂 silver/                       # Dados limpos e enriquecidos
│   └── 📂 gold/
│       └── best_movies.csv              # Dataset final para análise
│
├── 📂 notebooks/
│   └── analysis.ipynb                   # Análises exploratórias
│
├── docker-compose.yml                   # Container do Airflow
├── pyproject.toml                       # Dependências do projeto
├── uv.lock                              # Lockfile do ambiente
└── README.md
```

---

## 🚀 Como Executar o Projeto

### 1️⃣ Pré-requisitos

- Docker e Docker Compose instalados.
- Python configurado localmente, caso queira rodar os scripts fora do Airflow.
- Opcional: `uv` para gerenciamento do ambiente Python.

### 2️⃣ Subir o Airflow com Docker

Na raiz do projeto, execute:

```bash
docker-compose up -d
```

O Airflow ficará disponível em:

```text
http://localhost:8080
```

### 3️⃣ Recuperar a Senha do Airflow

Este projeto usa a imagem `apache/airflow:3.2.1` com `standalone`.

Para ver a senha gerada:

```bash
docker exec netflix_airflow cat /opt/airflow/simple_auth_manager_passwords.json.generated
```

O retorno será parecido com:

```json
{"admin": "sua_senha_aqui"}
```

Use:

```text
Usuário: admin
Senha: valor retornado no arquivo
```

### 4️⃣ Executar a DAG

No Airflow:

1. Acesse `http://localhost:8080`.
2. Localize a DAG `netflix_data_pipeline`.
3. Ative a DAG, caso esteja pausada.
4. Clique em **Trigger DAG**.
5. Acompanhe as tasks:

```text
extract_data → transform_silver → transform_gold
```

---

## 📊 Análise no Databricks

Após gerar a camada Gold, o arquivo `best_movies.csv` pode ser enviado para um Volume no Databricks:

```text
/Volumes/workspace/default/netflix_volume/best_movies.csv
```

Exemplo de criação da tabela SQL:

```sql
CREATE OR REPLACE TABLE gold_best_movies AS
SELECT *
FROM read_files(
  '/Volumes/workspace/default/netflix_volume/best_movies.csv',
  format => 'csv',
  header => true,
  inferSchema => true
);
```

### Top 10 Filmes Mais Bem Avaliados

```sql
SELECT
  title,
  ROUND(avg_rating, 2) AS rating,
  main_genre,
  total_votes
FROM gold_best_movies
ORDER BY avg_rating DESC
LIMIT 10;
```

### Média de Avaliação por Gênero

```sql
SELECT
  main_genre,
  ROUND(AVG(avg_rating), 2) AS avg_rating,
  COUNT(*) AS total_movies,
  SUM(total_votes) AS total_votes
FROM gold_best_movies
WHERE main_genre IS NOT NULL
GROUP BY main_genre
ORDER BY avg_rating DESC;
```

### Média de Avaliação por Década

```sql
SELECT
  decade,
  ROUND(AVG(avg_rating), 2) AS avg_rating,
  COUNT(*) AS total_movies,
  SUM(total_votes) AS total_votes
FROM gold_best_movies
WHERE decade IS NOT NULL
GROUP BY decade
ORDER BY decade;
```

---

## 📈 Principais Insights Gerados

- 🎥 Ranking dos filmes mais bem avaliados.
- 🗳️ Validação da nota média usando quantidade mínima de avaliações.
- 🎭 Análise de desempenho por gênero principal.
- 🕰️ Análise de filmes por década de lançamento.
- 📊 Base Gold pronta para dashboards no Databricks ou Power BI.

---

## ✅ Status do Projeto

| Etapa | Status |
| :--- | :---: |
| Organização Bronze/Silver/Gold | ✅ |
| Transformações com Pandas | ✅ |
| DAG no Airflow | ✅ |
| Execução com Docker | ✅ |
| Tabela no Databricks SQL | ✅ |
| Visualizações no Databricks | ✅ |
| Dashboard final no Power BI | 🚧 |

---

## 🧠 Aprendizados

Este projeto reforça conceitos essenciais de Engenharia de Dados:

- Modelagem de pipeline em camadas.
- Separação entre dado cru, dado tratado e dado analítico.
- Orquestração de tarefas com Airflow.
- Uso de Docker para ambiente reproduzível.
- Criação de métricas confiáveis na camada Gold.
- Consumo analítico da camada Gold com Databricks SQL.

---

<div align="center">
  <p>Feito com Python, Pandas, Airflow, Docker e foco em Engenharia de Dados.</p>
</div>
