import os
import subprocess

def run_python_file(
        working_directory: str, 
        file_path: str, 
        args: list[str] | None = None
        ) -> str:

    working_dir_abs = os.path.abspath(working_directory)
    full_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

    if os.path.commonpath([working_dir_abs, full_file_path]) != working_dir_abs:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(full_file_path):
        return f'Error: "{file_path}" does not exist or is not a regular file'

    if not full_file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'

    command = ["python", full_file_path]
    if args is not None:
        command.extend(args)

    
    try:
        return_string = ""
        proc = subprocess.run(command, 
                              cwd=working_dir_abs, 
                              capture_output=True, 
                              text=True, 
                              timeout=30,
                                )
        if proc.returncode != 0:
            return_string += f'Process exited with code {proc.returncode}\n'
        if not proc.stderr and not proc.stdout:
            return_string += f'No output produced\n'
        else:
            return_string += f'STDOUT: {proc.stdout}\n' if proc.stdout else ""
            return_string += f'STDERR: {proc.stderr}\n' if proc.stderr else ""
        return return_string       


    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a specified Python file within the working directory and returns its output",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to run, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional list of arguments to pass to the Python script",
                },
            },
            "required": ["file_path"],
        },
    },
}