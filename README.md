# 📚 Research Paper Management & Analysis Intelligence System (RAG-based)

An **AI-powered research assistant** that allows users to upload research paper PDFs and interact with them using **semantic search, question answering, and automatic summarization**.
Built using **LangChain, FAISS, Groq (LLaMA 3.1), HuggingFace embeddings, and Streamlit**.

This project simulates **real-world academic research intelligence platforms** used by universities, research labs, and AI-driven knowledge systems.

---

## 🚀 Key Features

* 📄 **Upload any research paper PDF dynamically**
* 🔍 **Semantic search across the paper using FAISS**
* 💬 **Context-aware Question Answering (RAG)**
* 🧠 **Automatic paper summarization**
* ⚡ **Fast and free LLM inference using Groq (LLaMA 3.1)**
* 🖥️ **Clean Streamlit-based UI**
* 💾 **Local vector storage (no paid services required)**

---

## 🧠 System Architecture (High-Level)

1. User uploads a **PDF research paper**
2. PDF is:

   * Parsed and cleaned
   * Split into semantic chunks
3. Chunks are converted into **vector embeddings**
4. Embeddings are stored in **FAISS**
5. User query triggers:

   * Relevant chunk retrieval
   * LLM response generation using **RAG**
6. Final answer is returned with **grounded context**

---

## 🛠️ Tech Stack

| Component    | Technology Used                     |
| ------------ | ----------------------------------- |
| LLM          | Groq – LLaMA 3.1 (FREE)             |
| Framework    | LangChain                           |
| Embeddings   | HuggingFace `sentence-transformers` |
| Vector Store | FAISS (local)                       |
| UI           | Streamlit                           |
| PDF Parsing  | PyPDF                               |
| Language     | Python                              |

---

## 📂 Project Structure

```
research-rag/
│
├── config/
│   └── settings.py          # API keys & configuration
│
├── core/
│   ├── document_processor.py # PDF loading & chunking
│   ├── embeddings.py        # HuggingFace embeddings
│   ├── vector_store.py      # FAISS vector store logic
│   └── chain.py             # RAG & LLM orchestration
│
├── app.py                   # Main Streamlit application
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/research-rag.git
cd research-rag
```

### 2️⃣ Create Virtual Environment (Recommended)

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file or set environment variables manually:

```bash
export GROQ_API_KEY="your_groq_api_key_here"
```

> 💡 Groq provides **free access** to LLaMA 3.1 models.

---

## ▶️ Running the Application

```bash
streamlit run app.py
```

The application will open in your browser automatically.

---

## 🧪 How to Use

1. Upload any **research paper PDF**
2. Wait for document processing & indexing
3. Ask questions such as:

   * *What problem does this paper solve?*
   * *What methodology is used?*
   * *What are the limitations?*
4. Generate a **summary** with one click

---

## 📌 Example Queries

* “What is the main contribution of this paper?”
* “Which datasets were used?”
* “How does this method differ from prior work?”
* “Summarize the paper in simple terms.”

---

## 🎯 Use Cases

* Academic research assistance
* Literature review acceleration
* Paper understanding without full reading
* Research paper exploration & Q&A
* AI-powered document intelligence systems

---

## 📈 Skills Demonstrated

* Retrieval Augmented Generation (RAG)
* Document intelligence for long-form PDFs
* Semantic search using FAISS
* LLM orchestration with LangChain
* Production-style Streamlit UI
* Clean modular backend design

---

## 🚧 Limitations & Future Improvements

* Multi-paper comparison support
* Citation graph & reference tracking
* Topic trend analysis
* Metadata enrichment (authors, venue, year)
* Persistent multi-user document library

---

## 📄 License

This project is for **educational and demonstration purposes**.

---

## 👤 Author

**Akshat Mishra**
* ✨ Optimize this README for **resume projects**
* 🎤 Prepare **interview explanation answers**
* 🧩 Add **architecture diagram description**
* 🚀 Extend this to **multi-PDF + comparison mode**

Just tell me 👍
