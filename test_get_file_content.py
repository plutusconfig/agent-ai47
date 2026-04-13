from functions.get_file_content import get_file_content

print("Result for lorem ipsum:")
result = get_file_content("calculator", "lorem.txt")
print(f"  Length: {len(result)}")
print(f"  Last 100 chars: {result[-100:]}")

print("Result for 'main.py' directory:")
result = get_file_content("calculator", "main.py")
for line in result.split("\n"):
    print(f"  {line}")    

print("Result for 'pkg/calculator.py' directory:")
result = get_file_content("calculator", "pkg/calculator.py")
for line in result.split("\n"):
    print(f"  {line}")

print("Result for '/bin/cat' directory:") 
result = get_file_content("calculator", "/bin/cat")
for line in result.split("\n"):
    print(f"  {line}")

print("Result for 'pkg/does_not_exist.py' directory:")
result = get_file_content("calculator", "pkg/does_not_exist.py")
for line in result.split("\n"):
    print(f"  {line}")
