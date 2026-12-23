# Generative AI

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1.x-1C3C3C)
![Groq](https://img.shields.io/badge/Groq-API-F55036)
![Google Gemini](https://img.shields.io/badge/Google_Gemini-API-4285F4?logo=googlegemini&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

A curated collection of Generative AI notebooks, experiments, and standalone applications built with Python, LangChain, Streamlit, and modern LLM providers (Groq, Google Gemini, OpenAI, Anthropic, and Hugging Face).

---

## Repository Structure

```text
Generative-AI/
├── Apps/                                  # Standalone Generative AI apps
│   ├── QandABot_EndtoEnd_LLM.py           # Streamlit Q&A chatbot web app (AskBuddy AI)
│   ├── QandABot_EndToEnd_LLM.ipynb        # Companion prototype notebook for the Q&A app
│   └── README.md
├── Notebooks/                             # Hands-on LLM experiments & tutorials
│   ├── 1_QandAChatbot_groq_api.ipynb      # Q&A chatbot powered by Groq & LangChain
│   ├── 2._ChatBot_Using_GroqGemini.ipynb  # Multi-model chatbot comparing Groq & Gemini
│   ├── 3_DynamicPrompts2.ipynb            # Dynamic prompt templates & LCEL chaining
│   └── 4_Chatbot_with_memory.ipynb        # Chatbot with message-based conversation memory (WIP)
├── .env.example                           # Environment variable template (no secrets)
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt                       # Python dependencies
```

---

## Apps

| App | Description | Provider / Stack |
|-----|-------------|------------------|
| [QandABot_EndtoEnd_LLM.py](Apps/QandABot_EndtoEnd_LLM.py) | **AskBuddy AI QnA Bot** — interactive Streamlit chat interface backed by `openai/gpt-oss-20b` (`ChatGroq`) with session-state message history. | Streamlit, LangChain, Groq API, `python-dotenv` |
| [QandABot_EndToEnd_LLM.ipynb](Apps/QandABot_EndToEnd_LLM.ipynb) | Companion prototype notebook for the end-to-end Q&A chatbot app. | LangChain, Google Gemini API, Streamlit |

---

## Notebooks

| # | Notebook | Description | Provider / Stack |
|---|----------|-------------|------------------|
| 1 | [1_QandAChatbot_groq_api.ipynb](Notebooks/1_QandAChatbot_groq_api.ipynb) | Basic Q&A chatbot invoking `openai/gpt-oss-120b` via `ChatGroq`. | LangChain, Groq API, `python-dotenv` |
| 2 | [2._ChatBot_Using_GroqGemini.ipynb](Notebooks/2._ChatBot_Using_GroqGemini.ipynb) | Multi-model chatbot comparing `openai/gpt-oss-20b` (`ChatGroq`) and `gemini-3.6-flash` (`ChatGoogleGenerativeAI`) with system/user prompts. | LangChain, Groq API, Google Gemini API, `python-dotenv` |
| 3 | [3_DynamicPrompts2.ipynb](Notebooks/3_DynamicPrompts2.ipynb) | Dynamic prompt templates using `ChatPromptTemplate`, `StrOutputParser`, and LCEL chaining (`prompts \| llm \| out`) with `openai/gpt-oss-20b` (`ChatGroq`). | LangChain, Groq API, `python-dotenv` |
| 4 | [4_Chatbot_with_memory.ipynb](Notebooks/4_Chatbot_with_memory.ipynb) | Chatbot exploring message-based conversation memory (`SystemMessage`, `HumanMessage`, `AIMessage`) with `openai/gpt-oss-20b` (`ChatGroq`) *(work in progress)*. | LangChain, Groq API, `python-dotenv` |

---

## Tech Stack

- **Language:** Python 3.12
- **Orchestration:** [LangChain](https://www.langchain.com/) (`langchain`, LCEL)
- **Web UI:** [Streamlit](https://streamlit.io/)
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
| `GROQ_API_KEY` | API key for Groq models (`ChatGroq`) | Required for Notebooks 1–4 & Q&A Streamlit app |
| `OPENAI_API_KEY` | API key for OpenAI models | Optional / Upcoming |
| `GOOGLE_API_KEY` | API key for Google Gemini models (`ChatGoogleGenerativeAI`) | Required for Notebook 2 |
| `ANTHROPIC_API_KEY` | API key for Anthropic Claude models | Optional / Upcoming |
| `HUGGINGFACEHUB_API_TOKEN` | Token for Hugging Face Hub | Optional / Upcoming |

> **Security Note:** `.env` is listed in `.gitignore`. Never commit real API keys or tokens to the repository.

### 5. Run a notebook or app

**Notebooks:** Open any notebook in `Notebooks/` in VS Code (with the Jupyter extension) or launch Jupyter:

```bash
jupyter notebook Notebooks/
```

**Streamlit Q&A App:**

```bash
streamlit run Apps/QandABot_EndtoEnd_LLM.py
```

---

## License

This project is licensed under the [MIT License](LICENSE).

## Author

**Ayush Salvi** — [@AyushSalvi1](https://github.com/AyushSalvi1)
