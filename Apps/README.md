# Apps

Standalone Generative AI applications built on top of the experiments in [`Notebooks/`](../Notebooks).

## Included Apps

- **`QandABot_EndtoEnd_LLM.py`** — **AskBuddy AI QnA Bot**, a Streamlit chat interface powered by LangChain and Groq (`openai/gpt-oss-20b`).
- **`QandABot_EndToEnd_LLM.ipynb`** — Companion prototype notebook for the Q&A bot.

## Running the Streamlit App

From the repository root (with your virtual environment activated and `GROQ_API_KEY` set in `.env`):

```bash
streamlit run Apps/QandABot_EndtoEnd_LLM.py
```
