# Generative AI

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1.x-1C3C3C)
![Groq](https://img.shields.io/badge/Groq-API-F55036)
![License](https://img.shields.io/badge/License-MIT-green)

A curated collection of Generative AI notebooks, experiments, and upcoming applications built with Python, LangChain, and modern LLM providers (Groq, Google Gemini, OpenAI, Anthropic, and Hugging Face).

---

## Repository Structure

```text
Generative-AI/
├── Apps/                                  # Standalone Generative AI apps (upcoming)
│   └── README.md
├── Notebooks/                             # Hands-on LLM experiments & tutorials
│   └── 1_QandAChatbot_groq_api.ipynb      # Q&A chatbot powered by Groq & LangChain
├── .env.example                           # Environment variable template (no secrets)
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt                       # Python dependencies
```

---

## Notebooks

| # | Notebook | Description | Provider / Stack |
|---|----------|-------------|------------------|
| 1 | [1_QandAChatbot_groq_api.ipynb](Notebooks/1_QandAChatbot_groq_api.ipynb) | Basic Q&A chatbot invoking `openai/gpt-oss-120b` via `ChatGroq`. | LangChain, Groq API, `python-dotenv` |

---

## Tech Stack

- **Language:** Python 3.12
- **Orchestration:** [LangChain](https://www.langchain.com/)
- **LLM Integrations:** `langchain-groq`, `langchain-google-genai`
- **Configuration:** `python-dotenv`

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/AyushSalvi1/Generative-AI.git
cd Generative-AI
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

To run the notebooks outside VS Code, also install Jupyter (`pip install jupyter`).

### 4. Configure environment variables

Copy `.env.example` to `.env` and add your API key(s):

```bash
cp .env.example .env
```

On Windows PowerShell:
```powershell
Copy-Item .env.example .env
```

| Variable | Description | Status |
|----------|-------------|--------|
| `GROQ_API_KEY` | API key for Groq models (`ChatGroq`) | Required for Notebook 1 |
| `OPENAI_API_KEY` | API key for OpenAI models | Optional / Upcoming |
| `GOOGLE_API_KEY` | API key for Google Gemini models | Optional / Upcoming |
| `ANTHROPIC_API_KEY` | API key for Anthropic Claude models | Optional / Upcoming |
| `HUGGINGFACEHUB_API_TOKEN` | Token for Hugging Face Hub | Optional / Upcoming |

> **Security Note:** `.env` is listed in `.gitignore`. Never commit real API keys or tokens to the repository.

### 5. Run a notebook

Open `Notebooks/1_QandAChatbot_groq_api.ipynb` in VS Code (with the Jupyter extension) or launch Jupyter:

```bash
jupyter notebook Notebooks/
```

---

## License

This project is licensed under the [MIT License](LICENSE).

## Author

**Ayush Salvi** — [@AyushSalvi1](https://github.com/AyushSalvi1)
