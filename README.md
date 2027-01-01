# DevTeam AI

A Streamlit multi-agent software development assistant.

## Setup (Windows PowerShell)

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Put your Groq API key in `.env`:

```env
GROQ_API_KEY=your_actual_groq_api_key
```

Run:

```powershell
streamlit run app.py
```

The API key is read server-side from `.env`; there is no browser API-key input. Never commit `.env`.
