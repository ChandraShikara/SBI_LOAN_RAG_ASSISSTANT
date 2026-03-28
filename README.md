# 🏦 SBI Loan AI Assistant (RAG)

 A Retrieval-Augmented Generation (RAG) assistant designed to provide expert-level advice on SBI (State Bank of India) loan products. By indexing official bank documents, ARIA ensures that responses are accurate, detailed, and professional.

---

## ✨ Features
* **Document Intelligence:** Uses LangChain to process and index PDF/Text documents.
* **Brain Power:** Powered by **Google Gemini 1.5 Pro** for senior-advisor level reasoning.
* **Vector Search:** Utilizes **ChromaDB** for fast and relevant information retrieval.
* **Conversation Memory:** Remembers previous questions to handle complex follow-up queries.
* **Modern UI:** Built with a clean, bank-branded **Streamlit** interface.

---

## 🚀 Getting Started

### 1. Prerequisites
* Python 3.9 or higher
* A [Google AI Studio API Key](https://aistudio.google.com/)

### 2. Installation
Clone this repository and install the required dependencies:
```bash
git clone [https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git)
cd RAG
pip install -r requirements.txt

3. Environment Setup
Create a .env file in the root directory and add your Gemini API key:

Code snippet
GEMINI_API_KEY=your_actual_api_key_hereGemini said
To make your GitHub repository look professional, your README.md should be clear, well-formatted, and provide all the necessary steps for someone else to set it up.

Here is a high-quality template specifically designed for your SBI Loan Assistant (ARIA) project.

Step 1: Create the file
In your RAG folder, create a new file named README.md.

Step 2: Paste this content
Copy and paste the following Markdown code into that file:

Markdown
# 🏦 ARIA: SBI Loan AI Assistant (RAG)

**ARIA** is a Retrieval-Augmented Generation (RAG) assistant designed to provide expert-level advice on SBI (State Bank of India) loan products. By indexing official bank documents, ARIA ensures that responses are accurate, detailed, and professional.

---

## ✨ Features
* **Document Intelligence:** Uses LangChain to process and index PDF/Text documents.
* **Brain Power:** Powered by **Google Gemini 1.5 Pro** for senior-advisor level reasoning.
* **Vector Search:** Utilizes **ChromaDB** for fast and relevant information retrieval.
* **Conversation Memory:** Remembers previous questions to handle complex follow-up queries.
* **Modern UI:** Built with a clean, bank-branded **Streamlit** interface.

---

## 🚀 Getting Started

### 1. Prerequisites
* Python 3.9 or higher
* A [Google AI Studio API Key](https://aistudio.google.com/)

### 2. Installation
Clone this repository and install the required dependencies:
```bash
git clone [https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git)
cd RAG
pip install -r requirements.txt
3. Environment Setup
Create a .env file in the root directory and add your Gemini API key:

Code snippet
GEMINI_API_KEY=your_actual_api_key_here
4. Ingest Data
Place your SBI PDF or text files inside the /data folder, then run the ingestion script to build the vector database:

Bash
python ingest.py

5. Launch the App
Start the Streamlit interface:

Bash
streamlit run app.py


Gemini said
To make your GitHub repository look professional, your README.md should be clear, well-formatted, and provide all the necessary steps for someone else to set it up.

Here is a high-quality template specifically designed for your SBI Loan Assistant (ARIA) project.

Step 1: Create the file
In your RAG folder, create a new file named README.md.

Step 2: Paste this content
Copy and paste the following Markdown code into that file:

Markdown
# 🏦 ARIA: SBI Loan AI Assistant (RAG)

**ARIA** is a Retrieval-Augmented Generation (RAG) assistant designed to provide expert-level advice on SBI (State Bank of India) loan products. By indexing official bank documents, ARIA ensures that responses are accurate, detailed, and professional.

---

## ✨ Features
* **Document Intelligence:** Uses LangChain to process and index PDF/Text documents.
* **Brain Power:** Powered by **Google Gemini 1.5 Pro** for senior-advisor level reasoning.
* **Vector Search:** Utilizes **ChromaDB** for fast and relevant information retrieval.
* **Conversation Memory:** Remembers previous questions to handle complex follow-up queries.
* **Modern UI:** Built with a clean, bank-branded **Streamlit** interface.

---

## 🚀 Getting Started

### 1. Prerequisites
* Python 3.9 or higher
* A [Google AI Studio API Key](https://aistudio.google.com/)

### 2. Installation
Clone this repository and install the required dependencies:
```bash
git clone [https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git)
cd RAG
pip install -r requirements.txt

```

### 3. Environment Setup

```
Create a .env file in the root directory and add your Gemini API key:

Code snippet
GEMINI_API_KEY=your_actual_api_key_here

```

### 4. Ingest Data
Place your SBI PDF or text files inside the /data folder, then run the ingestion script to build the vector database:

```
python ingest.py
```

### 5. Launch the App
Start the Streamlit interface:

```
streamlit run app.py
```

## 🛠️ Tech Stack
LLM: Google Gemini 1.5 Pro

Orchestration: LangChain

Vector Store: ChromaDB

Frontend: Streamlit

Embeddings: Google Generative AI Embeddings (models/embedding-001)


