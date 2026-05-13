import streamlit as st
from rag_engine import RAGEngine, Chunks
from llm_providers import OllamaProvider, OpenAIProvider
from config import Config
from datetime import datetime
import os
from io import BytesIO

# -----------------------------------------------------------------------------
# Load Configuration
# -----------------------------------------------------------------------------
config = Config()

# -----------------------------------------------------------------------------
# Session State
# -----------------------------------------------------------------------------
def init_session_state():
    defaults = {
        'chats': {},
        'documents': {},
        'current_doc': None,
        'document_options': [],
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

init_session_state()

# -----------------------------------------------------------------------------
# Initialize LLM Provider (cached so it persists across reruns)
# -----------------------------------------------------------------------------
@st.cache_resource(show_spinner="Initializing LLM provider...")
def get_llm_provider(
    provider: str,
    ollama_url: str,
    ollama_model: str,
    openai_key: str,
    openai_base: str,
    openai_model: str
):
    if provider == "ollama":
        return OllamaProvider(ollama_url, ollama_model)
    elif provider == "openai":
        if not openai_key:
            raise ValueError("OPENAI_API_KEY is required for OpenAI provider.")
        return OpenAIProvider(openai_key, openai_base, openai_model)
    else:
        raise ValueError(f"Unsupported LLM_PROVIDER: {provider}. Use 'ollama' or 'openai'.")

try:
    llm_provider = get_llm_provider(
        config.LLM_PROVIDER,
        config.OLLAMA_BASE_URL,
        config.OLLAMA_MODEL,
        config.OPENAI_API_KEY,
        config.OPENAI_BASE_URL,
        config.OPENAI_MODEL,
    )
    rag_engine = RAGEngine(
        llm_provider,
        chunk_size=config.CHUNK_SIZE,
        overlap=config.CHUNK_OVERLAP
    )
except Exception as e:
    st.error(f"Failed to initialize LLM provider: {e}")
    st.info("Check your `.env` file or environment variables.")
    st.stop()

# -----------------------------------------------------------------------------
# Document Loading (cached)
# -----------------------------------------------------------------------------
@st.cache_data
def load_document(file_bytes: bytes, filename: str):
    """Load text from PDF, DOCX, TXT, or MD files."""
    ext = os.path.splitext(filename)[1].lower()

    try:
        if ext == '.pdf':
            from PyPDF2 import PdfReader
            reader = PdfReader(BytesIO(file_bytes))
            parts = [page.extract_text() for page in reader.pages if page.extract_text()]
            return '\n'.join(parts)

        elif ext == '.docx':
            from docx import Document
            doc = Document(BytesIO(file_bytes))
            return '\n'.join([para.text for para in doc.paragraphs])

        elif ext in ('.txt', '.md'):
            return file_bytes.decode('utf-8')

        else:
            return None
    except Exception as e:
        raise RuntimeError(f"Error parsing {filename}: {e}")

@st.cache_data
def process_document(text: str, chunk_size: int, overlap: int) -> Chunks:
    """Chunk and vectorize document text."""
    words = text.split()
    step = max(1, chunk_size - overlap)
    chunks = []
    for i in range(0, len(words), step):
        chunk_words = words[i:i + chunk_size]
        if chunk_words:
            chunks.append(" ".join(chunk_words))

    import numpy as np
    vectors = {i: np.random.rand(128) for i, _ in enumerate(chunks)}
    return Chunks(chunks=chunks, vectors=vectors)

def initialize_document_options():
    st.session_state.document_options = sorted(list(st.session_state.documents.keys()))

# -----------------------------------------------------------------------------
# Sidebar
# -----------------------------------------------------------------------------
with st.sidebar:
    st.title("📄 Document RAG")

    with st.expander("⚙️ Configuration", expanded=False):
        st.write(f"**Provider:** `{config.LLM_PROVIDER}`")
        if config.LLM_PROVIDER == "ollama":
            st.write(f"**Model:** `{config.OLLAMA_MODEL}`")
            st.write(f"**URL:** `{config.OLLAMA_BASE_URL}`")
        else:
            st.write(f"**Model:** `{config.OPENAI_MODEL}`")
        st.write(f"**Chunk Size:** `{config.CHUNK_SIZE}`")
        st.write(f"**Overlap:** `{config.CHUNK_OVERLAP}`")

    st.divider()

    uploaded_file = st.file_uploader(
        "Upload Document",
        type=["pdf", "docx", "txt", "md"],
        help="Supported: PDF, Word, Text, Markdown"
    )

    if uploaded_file:
        doc_name = uploaded_file.name
        if doc_name not in st.session_state.documents:
            with st.spinner(f"Processing {doc_name}..."):
                file_bytes = uploaded_file.read()
                try:
                    text = load_document(file_bytes, doc_name)
                    if text is None:
                        st.error(f"Unsupported format: {doc_name}")
                    elif not text.strip():
                        st.warning("Document appears empty.")
                    else:
                        chunks_obj = process_document(text, config.CHUNK_SIZE, config.CHUNK_OVERLAP)
                        st.session_state.documents[doc_name] = {
                            'text': text,
                            'chunks': chunks_obj
                        }
                        if doc_name not in st.session_state.chats:
                            st.session_state.chats[doc_name] = []
                        st.session_state.current_doc = doc_name
                        initialize_document_options()
                        st.success(f"✅ Loaded '{doc_name}' ({len(chunks_obj.chunks)} chunks)")
                except Exception as e:
                    st.error(f"Failed to process: {e}")
        else:
            st.info(f"'{doc_name}' is already loaded.")

    # Document Management
    document_options = st.session_state.document_options
    current_document = None

    if document_options:
        st.divider()
        current_index = (
            document_options.index(st.session_state.current_doc)
            if st.session_state.current_doc in document_options
            else 0
        )
        current_document = st.selectbox(
            "Active Document",
            document_options,
            index=current_index
        )
        st.session_state.current_doc = current_document

        col1, col2 = st.columns(2)
        with col1:
            if st.button("🗑️ Clear Chat", use_container_width=True):
                st.session_state.chats[current_document] = []
                st.success("Chat cleared!")
                st.rerun()
        with col2:
            if st.button("❌ Remove Doc", use_container_width=True):
                del st.session_state.documents[current_document]
                del st.session_state.chats[current_document]
                initialize_document_options()
                remaining = st.session_state.document_options
                st.session_state.current_doc = remaining[0] if remaining else None
                st.success(f"Removed '{current_document}'")
                st.rerun()

# -----------------------------------------------------------------------------
# Main Chat Interface
# -----------------------------------------------------------------------------
st.title("💬 Chat with your Documents")

if not current_document:
    st.info("👈 Upload a document from the sidebar to get started.")
    st.markdown("""
    **Supported formats:** PDF · DOCX · TXT · MD
    
    Configure your LLM backend via the `.env` file.
    """)
    st.stop()

# Seed welcome message
if (
    current_document not in st.session_state.chats
    or not st.session_state.chats[current_document]
):
    st.session_state.chats[current_document] = [
        {
            'role': 'assistant',
            'text': f"Welcome! Ask me anything about **{current_document}**.",
            'timestamp': datetime.now(),
        }
    ]

# Render history
for message in st.session_state.chats.get(current_document, []):
    with st.chat_message(message['role']):
        st.write(message['text'])
        if message.get('timestamp'):
            st.caption(message['timestamp'].strftime("%Y-%m-%d %H:%M:%S"))

# Chat input
user_input = st.chat_input(f"Ask about {current_document}...")
if user_input:
    st.session_state.chats[current_document].append({
        "text": user_input,
        "role": "user",
        "timestamp": datetime.now()
    })

    with st.spinner("Thinking..."):
        try:
            doc_data = st.session_state.documents[current_document]
            answer = rag_engine.get_answer(doc_data['text'], user_input)
            st.session_state.chats[current_document].append({
                "text": answer,
                "role": "assistant",
                "timestamp": datetime.now()
            })
        except Exception as e:
            err = f"❌ Error: {str(e)}"
            st.error(err)
            st.session_state.chats[current_document].append({
                "text": err,
                "role": "assistant",
                "timestamp": datetime.now()
            })

    # Trim history if needed
    history = st.session_state.chats[current_document]
    if len(history) > config.MAX_CHAT_HISTORY * 2:
        st.session_state.chats[current_document] = [history[0]] + history[-(config.MAX_CHAT_HISTORY * 2 - 1):]

    st.rerun()

# Source Attribution & Export
if st.session_state.chats.get(current_document):
    history = st.session_state.chats[current_document]

    with st.expander("📚 Source Attribution", expanded=False):
        if history and history[-1]['role'] == 'assistant':
            last_answer = history[-1]['text']
            if not last_answer.startswith("❌ Error"):
                sources = rag_engine.get_source_chunks(last_answer)
                if sources and sources[0]['chunk_indices']:
                    st.write("**Sources:**")
                    for src in sources:
                        idx_str = ', '.join(map(str, src['chunk_indices']))
                        st.write(f"- Document: `{src['doc_name']}`, Chunks: `{idx_str}`")
                else:
                    st.write("No specific source chunks extracted.")
            else:
                st.write("No sources available for errors.")
        else:
            st.write("No assistant response yet.")

    st.divider()
    if st.button("💾 Export Chat to Markdown"):
        export_path = "exported_chat.md"
        try:
            with open(export_path, "w", encoding="utf-8") as f:
                f.write(f"# Chat Export: {current_document}\n\n")
                f.write(f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
                f.write("---\n\n")
                for chat in st.session_state.chats[current_document]:
                    role = chat['role'].capitalize()
                    t = chat['timestamp'].strftime("%Y-%m-%d %H:%M:%S") if chat.get('timestamp') else "Unknown"
                    f.write(f"### {role} ({t})\n\n{chat['text']}\n\n---\n\n")

            st.success(f"Exported to `{export_path}`")
            with open(export_path, "r", encoding="utf-8") as f:
                st.download_button(
                    "⬇️ Download Markdown",
                    f.read(),
                    file_name=f"chat_{current_document.replace(' ', '_')}.md",
                    mime="text/markdown"
                )
        except Exception as e:
            st.error(f"Export failed: {e}")