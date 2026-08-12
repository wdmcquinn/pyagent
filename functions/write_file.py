import os
def write_file(working_directory: str, file_path: str, content: str) -> str:
    working_dir_abs = os.path.abspath(working_directory)
    full_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
    valid_file_path = os.path.commonpath([working_dir_abs, full_file_path]) == working_dir_abs

    if not valid_file_path:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    if os.path.isdir(full_file_path):
        f'Error: Cannot write to "{file_path}" as it is a directory'

    try:
        os.makedirs(os.path.dirname(full_file_path), exist_ok= True)
        with open(full_file_path, "w") as f:
            f.write(content)
    except Exception as e:
        return f"Error: {e}"

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'