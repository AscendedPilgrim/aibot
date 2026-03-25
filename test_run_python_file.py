from functions.run_python_file import run_python_file

print('Run python file')
result = run_python_file("calculator", "main.py")
print(result)

print('Run calculator')
result = run_python_file("calculator", "main.py", ["3 + 5"])
print(result)

print('Run calculator tests')
result = run_python_file("calculator", "tests.py")
print(result)

print('Run main error')
result = run_python_file("calculator", "../main.py")
print(result)

print('Test non-existent')
result = run_python_file("calculator", "nonexistent.py")
print(result)

print('Test lorem ipsum')
result = run_python_file("calculator", "lorem.txt")
print(result)