from functions.get_files_info import get_files_info

def print_results(working_dir, directory):
    if directory == ".":
        print("Result for current directory:")
    else:
        print(f"Result for '{directory}':")

    print(get_files_info(working_dir, directory))

print_results("calculator", ".")
print_results("calculator", "pkg")
print_results("calculator", "/bin")
print_results("calculator", "../")

