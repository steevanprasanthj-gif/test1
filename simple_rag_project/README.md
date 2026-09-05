# 🌾 AgriTech AI Assistant

An AI-powered agriculture assistant built using **LangChain, FAISS, OpenAI and Streamlit**.

The application uses **Retrieval-Augmented Generation (RAG)** to retrieve relevant information from a local knowledge base and generate answers using an OpenAI language model.

---

## 🌱 Project Overview

The AgriTech AI Assistant helps users ask questions about agriculture and farming.

Users can ask questions related to:

* 🌾 Crop Cultivation
* 💧 Irrigation
* 🧪 Soil and Fertilizers
* 🐛 Pest Management
* 🌿 Organic Farming
* 📅 Crop Planning

The application retrieves relevant information from the local FAISS vector database before generating an answer.

---

## 🧠 What is RAG?

RAG stands for **Retrieval-Augmented Generation**.

The application follows three main steps:

1. **Retrieval** – FAISS searches for relevant information.
2. **Augmentation** – Retrieved information is added to the prompt.
3. **Generation** – OpenAI generates the final answer.

### RAG Flow

```text
Agriculture Website
        ↓
    Web Scraping
        ↓
 website_data.txt
        ↓
    Text Chunks
        ↓
 OpenAI Embeddings
        ↓
      FAISS
        ↓
 Relevant Documents
        ↓
 Context + Question
        ↓
    OpenAI LLM
        ↓
      Answer
        ↓
 Streamlit UI
```

---

## 🛠️ Technologies Used

| Technology    | Purpose                          |
| ------------- | -------------------------------- |
| Python        | Programming language             |
| LangChain     | RAG application framework        |
| OpenAI        | Embeddings and answer generation |
| FAISS         | Local vector database            |
| BeautifulSoup | Web scraping                     |
| Requests      | Accessing website data           |
| Streamlit     | User interface                   |
| LangSmith     | RAG monitoring and tracing       |
| python-dotenv | Environment variable management  |

---

## 📁 Project Structure

```text
simple_rag_project/
│
├── data/
│   └── website_data.txt
│
├── faiss_db/
│   ├── index.faiss
│   └── index.pkl
│
├── scrape_website.py
├── create_vector_db.py
├── rag_app.py
├── streamlit_app.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

Create a Python virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project folder.

Add your OpenAI and LangSmith configuration:

```text
OPENAI_API_KEY=your_openai_api_key

LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your_langsmith_api_key
LANGCHAIN_PROJECT=AgriTech-RAG
LANGCHAIN_ENDPOINT=https://api.smith.langchain.com
```

**Do not upload `.env` to GitHub.**

The `.env` file should be included in `.gitignore`.

---

## 🌐 Step 1 — Scrape Website Data

Run:

```bash
python scrape_website.py
```

The scraped information will be stored in:

```text
data/website_data.txt
```

---

## 🧩 Step 2 — Create FAISS Vector Database

Run:

```bash
python create_vector_db.py
```

This process:

1. Loads the text file.
2. Splits the text into chunks.
3. Creates OpenAI embeddings.
4. Stores the embeddings in FAISS.

The database will be created inside:

```text
faiss_db/
```

---

## 💬 Step 3 — Run RAG Application

The terminal version can be run using:

```bash
python rag_app.py
```

Enter a question when prompted.

Example:

```text
Ask your question:
What is this website about?
```

---

## 🌾 Step 4 — Run Streamlit Application

Start the AgriTech user interface:

```bash
streamlit run streamlit_app.py
```

The application provides:

* 🌾 AgriTech dashboard
* 💬 Chat interface
* 🔎 FAISS retrieval
* 🤖 OpenAI answer generation
* 📚 Retrieved information
* ⚙️ RAG settings
* 🧹 Conversation clearing

---

## 📊 LangSmith Monitoring

LangSmith is used to monitor and trace the RAG application.

It helps inspect:

* User questions
* Retrieval process
* LLM calls
* Prompts
* Responses
* Latency
* Errors

The LangSmith project is:

```text
AgriTech-RAG
```

---

## 🔎 Example Questions

Try questions such as:

```text
What is this website about?

What information is available?

What are the important farming practices?

How can farmers improve crop production?

What are the recommended irrigation practices?
```

The answers depend on the information available in the knowledge base.

---

## 🔐 Security

Never upload API keys to GitHub.

The following files should remain private:

```text
.env
venv/
```

They are included in `.gitignore`.

---

## 🚀 Future Improvements

Possible future enhancements:

* 🌦️ Live weather information
* 🌾 Crop recommendation system
* 🧪 Soil analysis
* 🐛 Pest detection
* 📱 Mobile-friendly interface
* 🌐 Multi-language support
* 📍 Location-based farming recommendations
* 📈 Farm analytics
* 🎤 Voice-based farmer assistant

---

## 👨‍💻 Project

**AgriTech AI Assistant – RAG Application**

Built using:

**Python + LangChain + FAISS + OpenAI + Streamlit + LangSmith**
