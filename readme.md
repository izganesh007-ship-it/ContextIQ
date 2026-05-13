<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/Ollama-000000?style=for-the-badge&logo=ollama&logoColor=white" />
  <img src="https://img.shields.io/badge/OpenAI-412991?style=for-the-badge&logo=openai&logoColor=white" />
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" />
</p>

<h1 align="center">📄 ContextIQ</h1>
<p align="center">
  <b>Flexible, Local-First Document RAG Chat</b><br>
  Upload PDFs, Word docs, or text files — then chat with them using <b>Ollama</b> (free & local) or <b>OpenAI</b> (cloud).
</p>

---

## 📑 Table of Contents

- [Features](#-features)
- [Project Structure](#-project-structure)
- [Quick Start (Ollama)](#-quick-start-ollama--free--local)
- [Cloud LLM Setup (OpenAI / Groq / etc.)](#-cloud-llm-setup-openai--groq--together--azure)
- [Configuration](#-configuration)
- [Troubleshooting](#-troubleshooting)
- [Roadmap](#-roadmap)
- [License](#-license)

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 📁 **Multi-format Upload** | Supports **PDF**, **DOCX**, **TXT**, and **MD** files |
| 🤖 **Swappable LLM Backend** | Switch between **Ollama** (local) and **OpenAI-compatible APIs** without touching code |
| ⚙️ **Environment-driven Config** | All settings managed via `.env` — zero hardcoded values |
| 💬 **Isolated Chat History** | Every document maintains its own independent conversation thread |
| 💾 **Markdown Export** | Download complete chat history with timestamps |
| 🔗 **Source Attribution** | Auto-extracts chunk references when the model cites sources |

---

## 🏗️ Project Structure

```
ContextIQ/
├── app.py              # Streamlit UI & session management
├── rag_engine.py       # Document chunking & RAG orchestration
├── llm_providers.py    # Abstracted LLM backends (Ollama / OpenAI)
├── config.py           # Centralized environment configuration
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variable template
└── README.md           # Project documentation
```

---

## 🚀 Quick Start (Ollama — Free & Local)

### 1. Clone the Repository
```bash
git clone https://github.com/izganesh007-ship-it/ContextIQ.git
cd ContextIQ
```

### 2. Create a Virtual Environment
```bash
python -m venv venv

# On Linux / macOS:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Install & Run Ollama
1. Download Ollama from [ollama.com](https://ollama.com)
2. Pull your preferred model:
```bash
ollama pull llama2
```
3. Start the Ollama server:
```bash
ollama serve
```
> ⚠️ **Keep this terminal running.** Ollama listens at `http://localhost:11434`.

### 5. Configure Environment
```bash
cp .env.example .env
```
Edit `.env` to change the model if desired:
```bash
OLLAMA_MODEL=llama3   # Options: llama2, llama3, mistral, codellama, etc.
```

### 6. Launch the Application
```bash
streamlit run app.py
```
Open your browser at **`http://localhost:8501`**.

---

## ☁️ Cloud LLM Setup (OpenAI / Groq / Together / Azure)

Set your provider and credentials in `.env`:

```bash
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-your-api-key-here
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_MODEL=gpt-3.5-turbo
```

### Using Groq
```bash
LLM_PROVIDER=openai
OPENAI_API_KEY=gsk-your-groq-key-here
OPENAI_BASE_URL=https://api.groq.com/openai/v1
OPENAI_MODEL=llama3-8b-8192
```

Restart the app:
```bash
streamlit run app.py
```

---

## ⚙️ Configuration Reference

| Variable | Default | Description |
|----------|---------|-------------|
| `LLM_PROVIDER` | `ollama` | Backend provider: `ollama` or `openai` |
| `OLLAMA_BASE_URL` | `http://localhost:11434` | Ollama server address |
| `OLLAMA_MODEL` | `llama2` | Model tag (must be pulled via Ollama) |
| `OPENAI_API_KEY` | *(empty)* | API key for cloud providers |
| `OPENAI_BASE_URL` | `https://api.openai.com/v1` | Base URL (change for Groq, Azure, etc.) |
| `OPENAI_MODEL` | `gpt-3.5-turbo` | Chat model identifier |
| `CHUNK_SIZE` | `500` | Words per document chunk |
| `CHUNK_OVERLAP` | `50` | Word overlap between consecutive chunks |
| `MAX_CHAT_HISTORY` | `100` | Maximum messages retained per document |

---

## 🛠️ Troubleshooting

| Problem | Cause & Solution |
|---------|------------------|
| `ConnectionError` to Ollama | Ollama server is not running. Execute `ollama serve` in a separate terminal before launching the app. |
| `Error parsing PDF` | The PDF may be image-based (scanned). This app currently supports text-based PDFs only. Pre-process scanned PDFs with OCR if needed. |
| `ImportError: openai` | You set `LLM_PROVIDER=openai` but the `openai` package is missing. Run `pip install -r requirements.txt`. |
| Document shows **0 chunks** | The file may be empty, image-only, or corrupted. Test with a simple `.txt` file to verify the pipeline. |
| UI shows **Unsupported format** | Ensure the file extension is exactly `.pdf`, `.docx`, `.txt`, or `.md`. |

---

## 🗺️ Roadmap

- [ ] Replace mock embeddings (`np.random`) with **Sentence-Transformers** for real semantic search
- [ ] Implement **similarity-based chunk retrieval** instead of sending the full document to the LLM
- [ ] Add **OCR support** for image-based PDFs (Tesseract / EasyOCR)
- [ ] Add **conversation memory** with automatic summarization of past turns
- [ ] Provide a **Docker image** for one-command deployment
- [ ] Add **multi-document chat** (cross-document querying)

---

## 🤝 Contributing

Contributions are welcome! If you find a bug or have an idea for an enhancement:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a **Pull Request**

---

## 📄 License

Distributed under the **MIT License**. See `LICENSE` for more information.

---

<p align="center">
  <b>Built with ❤️ by <a href="https://github.com/izganesh007-ship-it">izganesh007-ship-it</a></b>
</p>
