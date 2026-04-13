from functions.run_python_file import run_python_file

print("Result for 'main.py':")
result = run_python_file("calculator", "main.py")
for line in result.split("\n"):
    print(f"  {line}")    

print("Result for main2':")
result = run_python_file("calculator", "main.py", ["3 + 5"])
for line in result.split("\n"):
    print(f"  {line}")

print("Result for 'tests.py':") 
result = run_python_file("calculator", "tests.py")
for line in result.split("\n"):
    print(f"  {line}")

print("Result for 'dir/main.py':")
result = run_python_file("calculator", "../main.py")
for line in result.split("\n"):
    print(f"  {line}")

print("Result for 'nonexistent.py':")
result = run_python_file("calculator", "nonexistent.py")
for line in result.split("\n"):
    print(f"  {line}")

print("Result for 'lorem.txt':")
result = run_python_file("calculator", "lorem.txt")
for line in result.split("\n"):
    print(f"  {line}")

