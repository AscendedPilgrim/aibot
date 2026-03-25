import os
from google import genai
from google.genai import types

def get_files_info(working_directory, directory='.'):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory' 
        
        entries = os.listdir(target_dir)
        lines = []
        for each in entries:
            full_path = os.path.join(target_dir, each)
            size = os.path.getsize(full_path)
            is_dir = os.path.isdir(full_path)
            lines.append(f'- {each}: file_size={size} bytes, is_dir={is_dir}')
        return '\n'.join(lines)
    except Exception as e:
        return f'Error: {e}'
    
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Function which gets the contents of a file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required = ["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="A file path to read a file",
            ),
        },
    ),
)

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Function which runs the contents of a file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required = ['file_path'],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="A file path to run a file",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="The arguments for running the file",
                items=types.Schema(type=types.Type.STRING)
            ),
        },
    ),
)

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Function which writes the contents of a file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required = ['file_path', 'content'],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="A file path to write a file",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description='The content to write to the file.'
            ),
        },
    ),
)