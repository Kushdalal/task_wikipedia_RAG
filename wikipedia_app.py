import streamlit as st
import os
from dotenv import load_dotenv

from langchain_community.document_loaders import WikipediaLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate


# Load API key
load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("google_api_key")

st.title("Wikipedia Question Answer App")
user_input = st.text_input("enter topic which you want to ask")

loader = WikipediaLoader(query=user_input, load_max_docs=3)
docs = loader.load()
st.subheader("Wikipedia Pages Loaded")

for doc in docs:
    st.write(doc.metadata["title"])
# Ask question
question = st.text_input("Enter your question")

if st.button("Get Answer"):


    # Split text
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    documents = splitter.split_documents(docs)

    # Embeddings
    embeddings = GoogleGenerativeAIEmbeddings(
        model="gemini-embedding-001"
    )

    # Vector DB
    db = FAISS.from_documents(documents, embeddings)

    # Retrieve paragraph
    results = db.similarity_search(question, k=1)

    paragraph = results[0].page_content

    # LLM
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash"
    )

    prompt = ChatPromptTemplate.from_template("""
    You are a helpful AI assistant.
    Use only the provided context to answer the user's question.
    Do not use your own knowledge.
    If the answer is not present in the context, say: "please ask the questions in context only."

    Instructions:

    1. Carefully read the context.
    2. Find the relevant information.
    3. Answer the question clearly.
    4. After the answer, show the exact paragraph from the context where the answer was found.

    Output format:

    Answer: <Write the answer clearly based only on the context>

    Source Paragraph: <Provide the paragraph from the context where the answer was derived>

    Context:
    {context}
    Question:
    {input}
    """)
    
    formatted_prompt = prompt.format(
    context=paragraph,
    input=question
)
    response = llm.invoke(formatted_prompt)

    st.subheader("Answer")
    st.write(response.content)

    