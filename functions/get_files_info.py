import os
def get_files_info(working_directory: str, directory: str = '.') -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        tar_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        valid_tar_dir = os.path.commonpath([working_dir_abs, tar_dir]) == working_dir_abs
    except Exception as e:
        return(f'Error: {e}')
  
    if not valid_tar_dir:
        return(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')

    if not os.path.isdir(tar_dir):
        return(f'Error: "{directory}" is not a directory')
    directory_listing = ""
    try:
        listing = os.listdir(tar_dir)
        for item in listing:
            file_size = os.path.getsize(os.path.join(tar_dir,item))
            is_dir = os.path.isdir(os.path.join(tar_dir, item))
            directory_listing += f"  - {item}: file_size={file_size} bytes, is_dir={is_dir}\n"
    except Exception as e:
        return ("Error: {e}")
    
    return directory_listing

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}