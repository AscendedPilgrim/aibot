import os
from config import READ_CHARACTER_LENGTH

def get_file_content(working_directory, file_path):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_dir):
            return f'Error: File not found or is not a regular file: "{file_path}"' 
        
        try:
            with open(target_dir) as f:
                contents = f.read(READ_CHARACTER_LENGTH)
                if f.read(1):
                    contents += f'[...File "{file_path}" truncated at {READ_CHARACTER_LENGTH} characters]'
                return contents
        except Exception as e:
            return f'Error: {e}'
    except Exception as e:
        return f'Error: {e}'