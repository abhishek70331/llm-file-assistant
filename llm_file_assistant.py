import os, re
from google import genai
from dotenv import load_dotenv

from fs_tools import read_file, list_file, write_file, search_in_file

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


# def run_assistant(user_query: str):

#     response = client.models.generate_content(
#         model="gemini-2.0-flash-lite",
#         contents=user_query,
#         config={
#             "tools": [read_file, list_file, write_file, search_in_file]
#         }
#     )

#     candidate = response.candidates[0]
#     parts = candidate.content.parts

#     if parts:
#         part = parts[0]

#         if hasattr(part, "function_call"):
#             tool_name = part.function_call.name
#             args = dict(part.function_call.args)

#             print(f"\n[Gemini calling: {tool_name}]")

#             # Execute dynamically
#             tool_map = {
#                 "read_file": read_file,
#                 "list_file": list_file,
#                 "write_file": write_file,
#                 "search_in_file": search_in_file
#             }

#             result = tool_map[tool_name](**args)
#             return result

#     return response.text

def run_assistant(user_query: str):
    """
    Mock LLM decision engine.
    Parses user input and calls appropriate tool.
    """

    query = user_query.lower()

    # LIST FILES
    if "list" in query and "file" in query:
        match = re.search(r"in (.+)", query)
        directory = match.group(1) if match else "resumes"
        return list_file(directory)

    # READ FILE
    elif "read" in query:
        match = re.search(r"read (.+)", query)
        if match:
            filepath = match.group(1)
            return read_file(filepath)
        return {"status": "error", "message": "File path not specified"}

    # SEARCH IN FILE
    elif "search" in query:
        match = re.search(r"search (.+) for (.+)", query)
        if match:
            filepath = match.group(1)
            keyword = match.group(2)
            return search_in_file(filepath, keyword)
        return {"status": "error", "message": "Invalid search format"}

    # WRITE FILE
    elif "write" in query:
        match = re.search(r"write (.+) to (.+)", query)
        if match:
            content = match.group(1)
            filepath = match.group(2)
            return write_file(filepath, content)
        return {"status": "error", "message": "Invalid write format"}

    else:
        return "I cannot understand the request."