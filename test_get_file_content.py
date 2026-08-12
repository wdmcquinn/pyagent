from functions.get_file_content import get_file_content

def print_results(working_dir, file_path):
    result = get_file_content(working_dir, file_path)
    if result.startswith("Error: "):
        print(result)
    elif 'truncated' in result:    
        print(f"{file_path} length: {len(result)}")
        print(f"{file_path} truncated: {'truncated' in result}\n")
    else:
        print(result)

print_results("calculator", "lorem.txt")
print_results("calculator", "main.py")
print_results("calculator", "pkg/calculator.py")
print_results("calculator", "/bin/cat")
print_results("calculator", "pkg/does_not_exist.py")



