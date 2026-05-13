\# 📄 Document RAG Chat



A flexible, local-first \*\*Retrieval-Augmented Generation (RAG)\*\* chat interface built with Streamlit. Upload PDFs, Word docs, or text files and chat with them using any LLM — \*\*Ollama\*\* (local \& free) or \*\*OpenAI\*\* (cloud).



\---



\## ✨ Features



| Feature | Description |

|---------|-------------|

| 📁 \*\*Multi-format Upload\*\* | PDF, DOCX, TXT, MD |

| 🤖 \*\*Swappable LLM Backend\*\* | Ollama (local) or OpenAI-compatible APIs |

| ⚙️ \*\*Env-based Config\*\* | Zero code changes to switch models |

| 💬 \*\*Per-document Chat History\*\* | Each document gets its own isolated thread |

| 💾 \*\*Export to Markdown\*\* | Download full conversation history |

| 🔗 \*\*Source Attribution\*\* | Extracts chunk references from model responses |



\---



\## 🏗️ Project Structure
.

├── app.py              # Streamlit UI

├── rag\_engine.py       # Chunking \& RAG orchestration

├── llm\_providers.py    # LLM backend abstraction

├── config.py           # Environment configuration

├── requirements.txt    # Python dependencies

├── .env.example        # Template for environment variables

└── README.md           # You are here

plain

Copy



\---



\## 🚀 Quick Start (Ollama — Free \& Local)



\### 1. Clone \& Enter the Repo

```bash

git clone <your-repo-url>

cd <your-repo-name>

2\. Create Virtual Environment

bash

Copy

python -m venv venv



\# Linux / macOS

source venv/bin/activate



\# Windows

venv\\Scripts\\activate

3\. Install Dependencies

bash

Copy

pip install -r requirements.txt

4\. Install \& Run Ollama

Download Ollama from ollama.com, then pull a model:

bash

Copy

ollama pull llama2

ollama serve

Keep this terminal running. Ollama now listens at http://localhost:11434.

5\. Configure Environment

bash

Copy

cp .env.example .env

Edit .env if you want a different model:

bash

Copy

OLLAMA\_MODEL=llama3   # or mistral, codellama, etc.

6\. Launch the App

bash

Copy

streamlit run app.py

Open your browser at http://localhost:8501.

☁️ Using OpenAI / Groq / Together / Azure

Set your provider in .env:

bash

Copy

LLM\_PROVIDER=openai

OPENAI\_API\_KEY=sk-xxxxxxxx

OPENAI\_BASE\_URL=https://api.openai.com/v1

OPENAI\_MODEL=gpt-3.5-turbo

For Groq:

bash

Copy

LLM\_PROVIDER=openai

OPENAI\_API\_KEY=gsk\_xxxxxxxx

OPENAI\_BASE\_URL=https://api.groq.com/openai/v1

OPENAI\_MODEL=llama3-8b-8192

Restart the app:

bash

Copy

streamlit run app.py

⚙️ Configuration Reference

Table

Variable	Default	Description

LLM\_PROVIDER	ollama	Backend: ollama or openai

OLLAMA\_BASE\_URL	http://localhost:11434	Ollama server address

OLLAMA\_MODEL	llama2	Model tag pulled via Ollama

OPENAI\_API\_KEY	(empty)	API key for cloud providers

OPENAI\_BASE\_URL	https://api.openai.com/v1	Base URL (change for Groq, Azure, etc.)

OPENAI\_MODEL	gpt-3.5-turbo	Chat model name

CHUNK\_SIZE	500	Words per chunk

CHUNK\_OVERLAP	50	Word overlap between chunks

MAX\_CHAT\_HISTORY	100	Max messages retained per document

🛠️ Troubleshooting

Table

Problem	Solution

ConnectionError to Ollama	Run ollama serve in a separate terminal before starting the app.

Error parsing PDF	Ensure the PDF is text-based (not scanned images). For scanned PDFs, add OCR preprocessing.

ImportError: openai	You are using LLM\_PROVIDER=openai but didn't install dependencies. Run pip install -r requirements.txt.

Document shows "0 chunks"	The file may be image-only or corrupted. Try a .txt file first to verify the pipeline.

UI shows "Unsupported format"	Check the file extension is exactly .pdf, .docx, .txt, or .md.

🔮 Future Improvements

\[ ] Replace mock np.random vectors with real Sentence-Transformers embeddings

\[ ] Add similarity search to retrieve only relevant chunks instead of full document context

\[ ] Support image-based PDFs via OCR (Tesseract / EasyOCR)

\[ ] Add conversation memory (summarization of past turns)

\[ ] Deploy with Docker for one-command setup

📄 License

MIT — free to use, modify, and distribute.

