# Mini Projeto: Previsão de Preço de Imóveis com Python, ML, e Fast API

## Objetivo
Este projeto demonstra o ciclo completo de uma aplicação de **Machine Learning aplicada**, integrando:
- Treinamento de modelo de regressão linear com **Scikit-learn**.
- Criação de **API REST** com **FastAPI** para fornecer previsões.
- Armazenamento das previsões em **SQLite**.
- Análise de resultados usando **Pandas** e **SQL**.

O objetivo é praticar e demonstrar conhecimentos de **Python, ML, Pandas, SQL e APIs**, tudo em um projeto conciso e funcional.

---

## Instalar

1. Iniciar ambiente virtual
Windows PowerShell:

python -m venv venv

venv\Scripts\Activate

2. Instalar dependências

pip install -r requirements.txt

3. Inicializar banco de dados

python db_init.py

4. Treinar o modelo
python train_model.py

5. Rodar API
uvicorn main:app --reload


Acesse: http://127.0.0.1:8000/docs
 para testar via interface Swagger UI.

6. Testar endpoints

POST /predict

Envia dados de uma casa para receber o preço previsto. Depois de clicar em Try it out, preencha:

{
  "area": 100,
  "rooms": 3,
  "bathrooms": 2
}

![Mostra o objeto do POST para /predict](assets/1.png)


![Mostra o retorno do POST para /predict com a previsão do preço prevista pelo modelo treinado](assets/2.png)

GET /history
Retorna últimas previsões registradas.

![Mostra o retorno do GET para /history com a lista de predições geradas e salvas no db](assets/3.png)

GET /stats
Mostra estatísticas básicas das previsões.

![Mostra estatísticas básicas das previsões como valor mínimo, médio e máximo.](assets/4.png)

7. Consultar banco via Pandas

python inspect_db.py

Exibe registros e média de preço por número de quartos.

## Estrutura do Projeto
```
📦 mini_projeto
│
├── 📁 data/
│   └── houses.csv
│       → Dados de treino (histórico de casas e preços).
│
├── 📁 model/
│   └── model.pkl
│       → Modelo de Machine Learning treinado (regressão linear).
│
├── 🧠 train_model.py
│       → Lê houses.csv.
│       → Treina modelo Scikit-learn.
│       → Salva modelo em model/model.pkl.
│
├── 🧩 db_init.py
│       → Cria banco SQLite (db.sqlite3).
│       → Cria tabela “predictions” para registrar previsões.
│
├── ⚙️ main.py
│       → API FastAPI.
│       → Endpoint POST /predict → usa o modelo para prever preço e grava no banco.
│       → Endpoint GET /history → mostra últimas previsões com Pandas.
│       → Endpoint GET /stats → retorna estatísticas básicas (média, min, max).
│
├── 📊 inspect_db.py
│       → Lê banco com Pandas.
│       → Mostra registros e estatísticas agregadas com SQL.
│
├── 🗃️ db.sqlite3
│       → Banco local com histórico de previsões.
│
└── 📄 requirements.txt
        → Lista dependências do ambiente (FastAPI, Pandas, Scikit-learn, etc.).
```