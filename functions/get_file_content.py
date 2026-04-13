import os
from config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
        is_within_working_dir = os.path.commonpath([abs_working_dir, abs_file_path]) == abs_working_dir
        if not is_within_working_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(abs_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
    
        with open(abs_file_path, "r") as f:
            content = f.read(MAX_CHARS)
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                
    except Exception as e:
        return f'Error: {e}'
        
    return content
    

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the content that a file contains to a max. of 10,000 characters.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="file path to read content of a file from.",
            ),
        },
    ),
)          