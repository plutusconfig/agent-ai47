from functions.write_file import write_file

print("Result for 'lorem.txt':")
result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
for line in result.split("\n"):
    print(f"  {line}")    

print("Result for 'pkg/morelorem.txt':")
result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
for line in result.split("\n"):
    print(f"  {line}")

print("Result for '/tmp/temp.txt':") 
result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
for line in result.split("\n"):
    print(f"  {line}")