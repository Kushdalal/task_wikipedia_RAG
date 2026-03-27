# Wikipedia Question Answer App

##  Project Overview
This project is an AI-powered Question Answering application built using Streamlit , RAG and LangChain. It allows users to search for any topic on Wikipedia and ask questions based strictly on the retrieved content.

The system uses embeddings and a vector database (FAISS) to find the most relevant context and then generates accurate answers using Google Gemini.

---

##  Features
-  Search any topic from Wikipedia
-  Load multiple Wikipedia pages automatically
-  Smart text chunking for better understanding
-  Semantic search using embeddings
-  Context-based question answering
-  Displays source paragraph for transparency
-  Fast and interactive Streamlit UI

---

##  Tech Stack
- Python
- Streamlit
- LangChain
- Google Gemini (Generative AI)
- FAISS (Vector Database)
- Wikipedia Loader
- Python Dotenv

---

##  Project Structure
```
project/
├── wikipedia_app.py      # Main Streamlit application
├── .env                 # API keys
└── README.md            # Documentation
```

---

##  Installation

###  Clone the repository
```bash
git clone <your-repo-link>
cd project-folder
```

###  Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

###  Install dependencies
```bash
pip install streamlit langchain langchain-community langchain-google-genai faiss-cpu python-dotenv
```

---

##  Environment Setup

Create a `.env` file in the root folder and add:

```
GOOGLE_API_KEY=your_api_key_here
```

---

##  Run the Application

```bash
streamlit run wikipedia_app.py
```

---

##  How to Use

1. Enter a topic (e.g., **Artificial Intelligence**)
2. The app will load related Wikipedia pages
3. Enter your question
4. Click **Get Answer**
5. You will receive:
   -  Answer based only on context
   -  Source paragraph from Wikipedia

---

##  Notes
- The app answers strictly based on retrieved content
- If the answer is not found, it will respond accordingly
- Internet connection is required
- Make sure your API key is valid

---

##  Use Cases
-  Study and research
-  Quick fact-checking
-  Learning assistant
-  Knowledge exploration

---

##  License
This project is for educational purposes only.

---

##  Author
Kush 