SHL Assessment Recommender

Overview
This project is a conversational system that recommends SHL assessments based on job role descriptions. It uses a FastAPI backend, Streamlit frontend, and a structured assessment catalog to generate relevant results.

---

Project Structure

```
SHL_PROJECT/
├── backend.py
├── streamlit_app.py
├── catalog.csv
├── .env
└── README.md
```

---

Features

* Role-based assessment recommendations
* Returns top 3 most relevant assessments
* Uses SHL assessment catalog
* Simple rule-based scoring system
* FastAPI backend service
* Streamlit user interface
* Secure API key handling using environment variables

---

Setup Instructions

1. Install dependencies

```
pip install fastapi uvicorn pandas python-dotenv groq streamlit requests
```

---

2. Create environment file

Create a file named `.env` and add:

```
GROQ_API_KEY=your_api_key_here
```

---

3. Run backend server

```
uvicorn backend:app --reload
```

Backend will run at:

```
http://127.0.0.1:8000
```

---

4. Run frontend application

```
streamlit run streamlit_app.py
```

Frontend will open in browser at:

```
http://localhost:8501
```

---

How It Works

1. User enters job role or description
2. Backend extracts keywords such as Python, Java, API, backend
3. Assessments from catalog are scored based on relevance
4. Top 3 matching assessments are returned
5. Optional LLM response generates short explanation

---

Input Example
Need a Python backend developer who works on APIs and data processing

---

Output Example
Reply
Short explanation of suitable assessments based on role

Recommendations

* Python 3 Test
* Java 8 Assessment
* GSA

---

Technology Stack

* FastAPI
* Streamlit
* Pandas
* Groq API
* Python-dotenv

---

Design Notes

* Top 3 results are returned to ensure high relevance
* Rule-based scoring is used for simplicity and reliability
* LLM is used only for explanation, not ranking
* Environment variables are used for secure configuration

---

Future Improvements

* Semantic search using embeddings
* Multi-turn conversation support
* Assessment comparison feature
* Evaluation metrics (Recall@K)
* Cloud deployment

---
