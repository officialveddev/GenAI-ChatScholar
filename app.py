import os
import re

from flask import Flask, render_template, request, redirect
from pypdf import PdfReader

from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_text_splitters import CharacterTextSplitter

from langchain_classic.chains import ConversationalRetrievalChain
from langchain_classic.memory import ConversationBufferMemory

# ============================================================
# OLLAMA CONFIGURATION
# ============================================================

OLLAMA_BASE_URL = "http://localhost:11434"
OLLAMA_MODEL = "llama3.2"
EMBEDDING_MODEL = "nomic-embed-text"

# ============================================================
# GREETINGS
# ============================================================

start_greeting = ["hi", "hello"]
end_greeting = ["bye"]
way_greeting = ["who are you?"]

# ============================================================
# DATA DIRECTORY
# ============================================================

DATA_DIR = "__data__"

if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

# ============================================================
# FLASK APPLICATION
# ============================================================

app = Flask(__name__)

# ============================================================
# GLOBAL VARIABLES
# ============================================================

vectorstore = None
conversation_chain = None
chat_history = []
rubric_text = ""

# ============================================================
# INITIALIZE OLLAMA LLM
# ============================================================

llm = ChatOllama(
    model=OLLAMA_MODEL,
    base_url=OLLAMA_BASE_URL,
    temperature=0.4,
    num_predict=1500
)

# ============================================================
# INITIALIZE OLLAMA EMBEDDINGS
# ============================================================

embeddings = OllamaEmbeddings(
    model=EMBEDDING_MODEL,
    base_url=OLLAMA_BASE_URL
)

# ============================================================
# MESSAGE CLASSES
# ============================================================

class HumanMessage:
    def __init__(self, content):
        self.content = content

    def __repr__(self):
        return f"HumanMessage(content={self.content})"


class AIMessage:
    def __init__(self, content):
        self.content = content

    def __repr__(self):
        return f"AIMessage(content={self.content})"

# ============================================================
# EXTRACT TEXT FROM UPLOADED PDF DOCUMENTS
# ============================================================

def get_pdf_text(pdf_docs):

    text = ""

    for pdf in pdf_docs:

        if not pdf or not pdf.filename:
            continue

        pdf_txt = ""

        pdf_reader = PdfReader(pdf)

        for page in pdf_reader.pages:

            page_text = page.extract_text() or ""

            text += page_text + "\n"
            pdf_txt += page_text + "\n"

        # Save extracted text locally
        filename = os.path.join(
            DATA_DIR,
            os.path.basename(pdf.filename) + ".txt"
        )

        with open(filename, "w", encoding="utf-8") as op_file:
            op_file.write(pdf_txt)

    return text

# ============================================================
# SPLIT PDF TEXT INTO CHUNKS
# ============================================================

def get_text_chunks(text):

    text_splitter = CharacterTextSplitter(
        separator="\n",
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )
    chunks = text_splitter.split_text(text)
    return chunks

# ============================================================
# CREATE FAISS VECTOR STORE USING OLLAMA EMBEDDINGS
# ============================================================

def get_vectorstore(text_chunks):

    vectorstore = FAISS.from_texts(
        texts=text_chunks,
        embedding=embeddings
    )
    return vectorstore

# ============================================================
# CREATE CONVERSATIONAL RETRIEVAL CHAIN
# ============================================================

def get_conversation_chain(vectorstore):

    memory = ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True,
        output_key="answer"
    )

    conversation_chain = ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=vectorstore.as_retriever(
            search_kwargs={"k": 4}
        ),
        memory=memory
    )
    return conversation_chain

# ============================================================
# ESSAY GRADING USING OLLAMA
# ============================================================

def _grade_essay(essay):

    global rubric_text

    system_prompt = """
You are an expert essay grading assistant.

Your responsibilities:

1. Carefully read the submitted essay.
2. Evaluate the essay using the provided grading rubric.
3. Identify strengths and weaknesses.
4. Provide constructive feedback.
5. Provide a score according to the rubric.
6. Suggest improvements.
7. Respond ONLY in English.

GRADING RUBRIC:
""" + rubric_text

    messages = [
        ("system", system_prompt),
        ("human", "ESSAY:\n" + essay)
    ]

    response = llm.invoke(messages)

    data = response.content

    if not isinstance(data, str):
        data = str(data)

    # Escape model output before rendering as HTML.
    from markupsafe import escape
    data = str(escape(data))
    data = re.sub(r"\n", "<br>", data)
    return data

# ============================================================
# HOME PAGE
# ============================================================

@app.route("/")
def home():
    return render_template("new_home.html")

# ============================================================
# PROCESS UPLOADED PDF DOCUMENTS
# ============================================================

@app.route("/process", methods=["POST"])
def process_documents():

    global vectorstore
    global conversation_chain
    global chat_history

    pdf_docs = request.files.getlist("pdf_docs")

    if not pdf_docs or not any(pdf.filename for pdf in pdf_docs):
        return "Please upload at least one PDF document.", 400

    raw_text = get_pdf_text(pdf_docs)

    if not raw_text.strip():
        return "No extractable text found in the PDF documents.", 400

    text_chunks = get_text_chunks(raw_text)

    if not text_chunks:
        return "Unable to generate text chunks.", 400

    # Generate embeddings using Ollama
    vectorstore = get_vectorstore(text_chunks)

    # Initialize conversational retrieval
    conversation_chain = get_conversation_chain(vectorstore)

    # Reset previous conversation
    chat_history = []
    return redirect("/chat")

# ============================================================
# PDF CHATBOT
# ============================================================

@app.route("/chat", methods=["GET", "POST"])
def chat():

    global vectorstore
    global conversation_chain
    global chat_history

    if conversation_chain is None:
        return redirect("/")

    if request.method == "POST":

        user_question = request.form.get(
            "user_question", ""
        ).strip()

        if user_question:

            response = conversation_chain.invoke({
                "question": user_question
            })

            chat_history = response["chat_history"]

    return render_template(
        "new_chat.html",
        chat_history=chat_history
    )

# ============================================================
# PDF CHAT PAGE
# ============================================================

@app.route("/pdf_chat", methods=["GET", "POST"])
def pdf_chat():
    return render_template("new_pdf_chat.html")

# ============================================================
# ESSAY GRADING
# ============================================================

@app.route("/essay_grading", methods=["GET", "POST"])
def essay_grading():

    global rubric_text

    result = None
    text = ""

    if request.method == "POST":

        # Save rubric
        if request.form.get("essay_rubric"):

            rubric_text = request.form.get(
                "essay_rubric", ""
            )

            return render_template(
                "new_essay_grading.html"
            )

        pdf_file = request.files.get("file")

        # Essay uploaded as PDF
        if pdf_file and pdf_file.filename:

            text = extract_text_from_pdf(pdf_file)

        else:

            # Essay entered manually
            text = request.form.get(
                "essay_text", ""
            )

        if text.strip():

            result = _grade_essay(text)

        else:

            result = "Please provide an essay to grade."

    return render_template(
        "new_essay_grading.html",
        result=result,
        input_text=text
    )
    
# ============================================================
# ESSAY RUBRIC PAGE
# ============================================================

@app.route("/essay_rubric", methods=["GET", "POST"])
def essay_rubric():
    return render_template("new_essay_rubric.html")

# ============================================================
# EXTRACT TEXT FROM PDF
# ============================================================

def extract_text_from_pdf(pdf_file):
    pdf_reader = PdfReader(pdf_file)
    text = ""
    for page in pdf_reader.pages:
        page_text = page.extract_text() or ""
        text += page_text + "\n"
    return text

# ============================================================
# RUN FLASK APPLICATION
# ============================================================
if __name__ == "__main__":
    app.run(host="127.0.0.1",port=5000,debug=True)