# AI-Powered PDF Chatbot and Essay Grading System

An AI-powered web application built using Flask, LangChain,
Ollama, and FAISS.

The application allows users to upload PDF documents, ask
questions about their content, and evaluate essays using
custom grading rubrics.

All AI processing is performed locally using Ollama,
eliminating the need for paid cloud-based AI APIs.

## Features

### 1. PDF Chatbot
- Upload one or multiple PDF documents.
- Extract text from uploaded PDFs.
- Generate vector embeddings using Ollama.
- Store document embeddings using FAISS.
- Ask questions about uploaded documents.
- Retrieve relevant document content.
- Maintain conversational context for follow-up questions.

### 2. AI Essay Grading
- Enter custom essay grading rubrics.
- Upload essays as PDF documents.
- Enter essays manually.
- Evaluate essays using Ollama.
- Generate detailed grading feedback in Chinese.
- Identify strengths, weaknesses, and improvements.

### 3. Modern User Interface
- Responsive design using Tailwind CSS.
- Light Red and Black color theme.
- Gradient buttons and headers.
- Simple PDF upload interface.
- Interactive chat interface.
- Dedicated essay grading pages.

## Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Backend programming |
| Flask | Web application framework |
| Ollama | Local LLM inference |
| Llama 3.2 | Chat and essay evaluation |
| LangChain | LLM application orchestration |
| FAISS | Vector similarity search |
| Nomic Embed Text | Text embeddings |
| pypdf | PDF text extraction |
| HTML | Frontend structure |
| Tailwind CSS | UI styling |
| Jinja2 | HTML template rendering |

## System Architecture

PDF Chatbot Workflow:

1. User uploads PDF documents.
2. Flask receives the uploaded files.
3. pypdf extracts text from PDFs.
4. LangChain splits text into chunks.
5. Ollama generates text embeddings.
6. FAISS stores the embeddings.
7. User submits a question.
8. FAISS retrieves relevant document chunks.
9. Ollama generates a contextual answer.
10. Flask displays the response.

Essay Grading Workflow:

1. User enters an essay grading rubric.
2. User uploads a PDF or enters essay text.
3. Flask extracts the essay content.
4. The essay and rubric are sent to Ollama.
5. Ollama evaluates the essay.
6. Grading feedback is generated in Chinese.
7. Results are displayed in the application.

## Project Structure

AI-PDF-Chatbot/
|
|-- app.py
|-- requirements.txt
|-- README.md
|
|-- templates/
|   |-- new_home.html
|   |-- new_pdf_chat.html
|   |-- new_chat.html
|   |-- new_essay_rubric.html
|   |-- new_essay_grading.html
|
|-- __data__/
|   |-- Extracted PDF text files
|
|-- .gitignore

Note: The __data__ directory is automatically created
when the application starts.

## Prerequisites

Before running the application, install:

- Python 3.10 or later
- Ollama
- pip
- Git (optional)

Ensure your computer has sufficient RAM to run
the selected Ollama model.

## Installation

### Step 1: Clone the Repository

git clone <your-repository-url>

cd AI-PDF-Chatbot

Alternatively, download the project files manually.

### Step 2: Create a Virtual Environment

Windows:

python -m venv venv

venv\Scripts\activate

macOS/Linux:

python3 -m venv venv

source venv/bin/activate

### Step 3: Install Dependencies

pip install -r requirements.txt

The requirements.txt file contains:

langchain
langchain-community
langchain-classic
langchain-text-splitters
langchain-ollama
faiss-cpu
pypdf
flask
python-dotenv

## Ollama Setup

### Step 1: Install Ollama

Download Ollama from:

https://ollama.com

Follow the installation instructions for your operating system.

### Step 2: Download the Language Model

ollama pull llama3.2

### Step 3: Download the Embedding Model

ollama pull nomic-embed-text

### Step 4: Verify Installed Models

ollama list

Both models should appear in the installed model list.

### Step 5: Start Ollama

ollama serve

Note: If the Ollama desktop application is already
running, starting another server is unnecessary.

## Application Configuration

Open app.py.

The application uses the following Ollama configuration:

OLLAMA_BASE_URL = "http://localhost:11434"

OLLAMA_MODEL = "llama3.2"

EMBEDDING_MODEL = "nomic-embed-text"

The LLM is initialized using ChatOllama.

Document embeddings are generated using OllamaEmbeddings.

No OpenAI API key is required.

## Running the Application

Start the Flask server:

python app.py

The application runs at:

http://127.0.0.1:5000

Open this address in your web browser.

## How to Use

### PDF Chatbot

1. Open the application homepage.
2. Click PDF Chat.
3. Upload one or multiple PDF documents.
4. Click Process.
5. Wait for document processing.
6. Enter a question about the uploaded documents.
7. Click Submit.
8. View the AI-generated answer.

Example Questions:

- Summarize the uploaded document.
- What are the key findings?
- Explain the main concepts.
- What conclusions are presented?
- Provide a detailed summary.

### Essay Grading

1. Open the homepage.
2. Click Essay Grading System.
3. Enter your custom grading rubric.
4. Click Continue.
5. Upload an essay PDF or enter essay text.
6. Click Process.
7. Review the grading feedback.

Example Grading Rubric:

Evaluate the essay using these criteria:

1. Grammar and Language - 20 marks
2. Content Quality - 30 marks
3. Organization - 20 marks
4. Creativity - 15 marks
5. Clarity - 15 marks

Total: 100 marks

Provide detailed feedback and suggestions for improvement.

The application generates grading feedback in Chinese.

## Flask Routes

| Route | Method | Description |
|-------|--------|-------------|
| / | GET | Homepage |
| /pdf_chat | GET, POST | PDF upload page |
| /process | POST | Process uploaded PDFs |
| /chat | GET, POST | PDF chatbot |
| /essay_rubric | GET, POST | Essay rubric page |
| /essay_grading | GET, POST | Essay evaluation |

## Models Used

### Llama 3.2

Used for:
- PDF question answering
- Conversational responses
- Essay grading
- Feedback generation

### Nomic Embed Text

Used for:
- Generating document embeddings
- Converting text chunks into vectors
- Supporting semantic similarity search

### FAISS

Used for:
- Storing document vectors
- Similarity searching
- Retrieving relevant PDF content

## Troubleshooting

### Ollama Connection Error

Problem:

Connection refused at localhost:11434.

Solution:

Ensure Ollama is running.

ollama serve

### Model Not Found

Problem:

Ollama cannot find the requested model.

Solution:

ollama pull llama3.2

ollama pull nomic-embed-text

### Missing Python Package

Problem:

ModuleNotFoundError

Solution:

pip install -r requirements.txt

### PDF Text Extraction Fails

Problem:

No text is extracted from a PDF.

Possible Cause:

The PDF contains scanned images instead of selectable text.

Solution:

Use an OCR-enabled PDF processing solution.

### Slow Response Generation

Possible Causes:

- Limited available RAM
- CPU-only inference
- Large uploaded documents
- Insufficient processing resources

Possible Solutions:

- Use smaller PDF documents.
- Reduce the number of retrieved chunks.
- Use a smaller compatible Ollama model.
- Enable supported GPU acceleration.

## Important Limitations

### Conversation Storage

Conversation history is currently maintained in memory.

Restarting the Flask application clears the conversation.

### Multi-User Support

The current implementation uses global variables for
conversation state and grading rubrics.

It is intended for local development and demonstration.

A production deployment should use session-specific
conversation storage and isolated document indexes.

### PDF Processing

Text-based PDFs are supported.

Scanned documents require additional OCR processing.

### Data Privacy

LLM inference and embedding generation run locally
through Ollama.

However, the frontend loads Tailwind CSS and images
from external URLs.

The application should not be considered fully offline
unless these frontend resources are hosted locally.

### Security

Flask debug mode should be disabled in production.

Uploaded files should be validated and restricted
before processing.

## Future Enhancements

- Support additional document formats.
- Add OCR for scanned PDFs.
- Implement persistent FAISS storage.
- Add user authentication.
- Support multiple independent chat sessions.
- Add chat history persistence.
- Provide downloadable essay grading reports.
- Support multilingual essay grading.
- Add streaming AI responses.
- Improve document retrieval and citations.
- Add configurable Ollama model selection.

## Benefits of Using Ollama

- No OpenAI API key required.
- No paid inference API required.
- Local AI model execution.
- Greater control over document processing.
- Support for multiple open-weight models.
- Suitable for experimentation and development.

## Disclaimer

AI-generated answers and essay grades may contain
inaccuracies.

Users should verify important information and review
grading results before making consequential decisions.

## License

No license has been specified for this project.

Add a LICENSE file if you intend to distribute
the project under an open-source license.