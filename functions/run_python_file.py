import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=None):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
        is_within_working_dir = os.path.commonpath([abs_working_dir, abs_file_path]) == abs_working_dir
        
        if not is_within_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(abs_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not abs_file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", abs_file_path]
        if args != None:
            command.extend(args)
        
        result =subprocess.run(command, cwd=abs_working_dir, capture_output=True, text=True, timeout=30)
        
        output= ""
        if result.returncode != 0:
            return f"Process exited with code {returncode}"
        if result.stdout:

            output += 'STDOUT:' + result.stdout
        if result.stderr:
            output += 'STDERR:' + result.stderr
        return output
        
    except Exception as e:
        return f"Error: executing Python file: {e}"
        
        
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run a python file script",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path",],        
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="path to python file that will be run",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING,),
                description="additional arguments to the function",                
            ),
        },
    ),
)              
        