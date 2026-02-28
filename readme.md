# LLM-Powered File System Assistant

## 📌 Overview

This project implements an LLM-powered file system assistant capable of:

- Reading resume files (PDF, TXT, DOCX)
- Listing files with metadata
- Searching for keywords within files
- Writing content to files
- Dynamically selecting tools via LLM function calling

The system is designed with modular architecture separating:

- Tool Layer (File operations)
- LLM Decision Layer
- CLI Interface Layer

---

## 🎯 Learning Objectives Covered

- LLM Function Calling / Tool Use
- Structured Tool Interfaces
- File I/O Handling
- Document Parsing (PDF, DOCX, TXT)
- Error Handling and Validation
- Clean Modular Backend Design

---

## 🏗 Project Structure

```

LLM-Powered/
│
├── fs_tools.py              # Core file system tools
├── llm_file_assistant.py    # Gemini LLM integration
├── main.py                  # CLI entry point
├── resumes/                 # Sample resume files
├── requirements.txt
└── README.md

```

---

## ⚙️ Part A – Core File System Tools

Implemented in `fs_tools.py`

### 1️⃣ read_file(filepath: str) → dict

- Supports: `.txt`, `.pdf`, `.docx`
- Extracts text content
- Returns structured metadata:
  - filename
  - size
  - modified time
- Handles unsupported types and missing files gracefully

---

### 2️⃣ list_files(directory: str, extension: str = None) → list

- Lists files inside directory
- Optional extension filter
- Returns:
  - file name
  - file size
  - last modified timestamp

---

### 3️⃣ write_file(filepath: str, content: str) → dict

- Writes content to file
- Automatically creates directories if needed
- Returns success/error response

---

### 4️⃣ search_in_file(filepath: str, keyword: str) → dict

- Case-insensitive search
- Returns matching lines with surrounding context
- Returns match count

---

## 🤖 Part B – LLM Integration (Gemini)

Implemented in `llm_file_assistant.py`

- Integrated using Google Gemini API (`google-genai`)
- Tools registered as Python callables
- Gemini dynamically selects appropriate tool
- Structured response returned to CLI

Example queries:

```

List files in resumes
Read resumes/test.txt
Search resumes/test.txt for Python
Write Hello world to output/test.txt

```

---

## ⚠️ Note on API Quota

During development, free-tier Gemini API quota may be exhausted.

To enable full functionality:

1. Enable billing in Google Cloud Console
2. Ensure Gemini API is enabled
3. Set environment variable:

```

GEMINI_API_KEY=your_api_key

```

The architecture supports live tool calling once quota is available.

---

## 🚀 How to Run

### 1️⃣ Create Virtual Environment

```

py -3 -m venv venv
venv\Scripts\activate

```

### 2️⃣ Install Dependencies

```

pip install -r requirements.txt

```

### 3️⃣ Set API Key

Create `.env` file:

```

GEMINI_API_KEY=your_api_key_here

```

### 4️⃣ Run Application

```

python main.py

```

## 🧠 Design Highlights

- Clean separation of concerns
- Structured tool response format
- Error-safe file handling
- LLM tool-call driven architecture
- Easily extendable for:
  - Resume summarization
  - Embedding search
  - FastAPI backend integration

---

## 🔮 Future Improvements

- Add semantic search with embeddings
- Convert CLI into REST API (FastAPI)
- Add async processing for large files
- Add logging & monitoring
- Dockerize for deployment

---