PDF Q&A Chatbot (RAG)

An interactive chatbot that answers questions from your uploaded PDFs using a Retrieval-Augmented Generation (RAG) pipeline. Upload any text-based PDF, ask questions in plain English, and get grounded answers pulled directly from the document.


✨ Features


Chat with your PDFs — upload any text-based document and ask natural-language questions
RAG pipeline — document chunking → embeddings → vector retrieval → LLM answer generation
Provider-agnostic design — switch between LLM and embedding providers via config, with zero code changes
Free to run — uses local HuggingFace embeddings and works with Gemini's free tier
Clean chat UI — built with Streamlit, with conversation history and a simple sidebar upload flow



🛠️ Tech Stack

LayerTechnologyLanguagePythonUIStreamlitRAG orchestrationLangChainVector storeChromaDBEmbeddingsHuggingFace (all-MiniLM-L6-v2) — local & freeLLMGemini / Claude / OpenAI (configurable)PDF parsingpypdf


🏗️ Architecture

The project follows a clean separation of concerns, with each module owning a single responsibility:

pdf-qa-chatbot/
├── app.py            → Streamlit UI
├── config.py         → Provider & model configuration
├── pdf_utils.py      → PDF text extraction
├── vectorstore.py    → Chunking + embeddings + ChromaDB
├── qa_chain.py       → LLM chain logic
├── requirements.txt  → Dependencies
└── .env              → API keys (not committed)

FileResponsibilityapp.pyStreamlit interface and chat flowpdf_utils.pyExtracts raw text from uploaded PDFsvectorstore.pySplits text, generates embeddings, builds the ChromaDB indexqa_chain.pyWires up the retriever, prompt, and LLM into a RAG chainconfig.pyCentral config for swapping models and providers


⚙️ How RAG Works Here


Extract — PDF text is pulled out using pypdf
Chunk — text is split into overlapping chunks with RecursiveCharacterTextSplitter
Embed — each chunk is converted into a vector embedding
Store — embeddings are indexed in ChromaDB
Retrieve — on each question, the top relevant chunks are fetched via similarity search
Generate — retrieved context + question are passed to the LLM to produce a grounded answer



🚀 Getting Started

1. Clone the repo

bashgit clone https://github.com/anushkagautam-16/PDF_QA-ChatBot.git
cd PDF_QA-ChatBot

2. Create a virtual environment

bashpython -m venv venv

# Activate it
source venv/bin/activate      # Mac/Linux
venv\Scripts\activate         # Windows

3. Install dependencies

bashpip install -r requirements.txt

4. Set up your API key

Create a .env file in the project root:

envGOOGLE_API_KEY=your_gemini_key_here

LLM_PROVIDER=gemini
LLM_MODEL=gemini-2.5-flash-lite

EMBEDDING_PROVIDER=huggingface
EMBEDDING_MODEL=all-MiniLM-L6-v2

CHUNK_SIZE=500
CHUNK_OVERLAP=100
RETRIEVAL_K=4
LLM_TEMPERATURE=0


Get a free Gemini API key from Google AI Studio.



5. Run the app

bashstreamlit run app.py

The app opens automatically at http://localhost:8501.


🔄 Switching Models

Thanks to the provider-agnostic config, swapping models needs no code changes — just edit .env:

Use Claude instead of Gemini:

envLLM_PROVIDER=anthropic
LLM_MODEL=claude-sonnet-4-6

Use OpenAI embeddings instead of HuggingFace:

envEMBEDDING_PROVIDER=openai
EMBEDDING_MODEL=text-embedding-3-small


📌 Notes


Works best with text-based PDFs. Scanned/image-only PDFs won't extract text without OCR.
HuggingFace embeddings run locally — the first run downloads a small (~80MB) model.
The ChromaDB index is in-memory by default and resets when the app restarts.



📝 License

This project is open source and available under the MIT License.
