import os
from google.genai import types


def write_file(working_directory, file_path, content):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
        is_within_working_dir = os.path.commonpath([abs_working_dir, abs_file_path]) == abs_working_dir
        
        if not is_within_working_dir:
            return f'Error: Cannot write to "{abs_file_path}" as it is outside the permitted working directory'
        if os.path.isdir(abs_file_path):
            return f'Error: Cannot write to "{abs_file_path}" as it is a directory'
        
        os.makedirs(os.path.dirname(abs_file_path), exist_ok=True)
      
        with open(abs_file_path, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{abs_file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f'Error: {e}'
    
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Overwrite content in a file with given replacement",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path", "content"],        
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="path to file getting overwritten",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="content to overwrite with",                
            ),
        },
    ),
)              
