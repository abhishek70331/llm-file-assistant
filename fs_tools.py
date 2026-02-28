import os
from datetime import datetime
from PyPDF2 import PdfReader
from docx import Document

def read_file(filepath: str) -> dict:
    try:
        if not os.path.exists(filepath):
            return {"error": "File not found."}
        ext = os.path.splitext(filepath)[1].lower()
        content = ""
        if ext == '.txt':
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
        elif ext == '.pdf':
            reader = PdfReader(filepath)
            for page in reader.pages:
                content += page.extract_text() or ""
        elif ext == '.docx':
            doc = Document(filepath)
            for para in doc.paragraphs:
                content += para.text + "\n"        
        else:
            return {"status": "error", "message": "Unsupported file type"}   

        metadata = {
            "filename": os.path.basename(filepath),
            "size": os.path.getsize(filepath),
            "modified_time":datetime.fromtimestamp(
                os.path.getmtime(filepath)).isoformat()
        }
        return {
            "status": "success",
            "metadata": metadata,
            "content": content
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}
    
def list_file(directory: str, extension: str = None) -> list:
    try:
        if not os.path.exists(directory):
            return {"error": "Directory not found."}
        files = []

        for file in os.listdir(directory):
            filepath = os.path.join(directory, file)

            if os.path.isfile(filepath):
                if extension and not file.endswith(extension):
                    continue
                files.append({
                    "name": file,
                    "size": os.path.getsize(filepath),
                    "modified_time": datetime.fromtimestamp(
                        os.path.getmtime(filepath)
                    ).isoformat()
                })
        return files
    except Exception:
        return[]

def write_file(filepath: str, content: str) -> dict:
    try:
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return {"status": "success", "message": "File written successfully."}
    except Exception as e:
        return {"status": "error", "message": str(e)}


def search_in_file(filepath: str, keyword: str) -> dict:
    try:
        result = read_file(filepath)

        if result["status"] != "success":
            return result
        
        content = result["content"]
        keyword_lower = keyword.lower()

        lines = content.split("\n")
        matches = []

        for i, line in enumerate(lines):
            if keyword_lower in line.lower():
                context = lines[max(0, i-1): min(len(lines), i+2)]
                matches.append("\n".join(context))
        return {
            "status": "success",
            "matches": matches,
            "count": len(matches)
        }
    except Exception as e: 
        return {"status": "error", "message": str(e)}