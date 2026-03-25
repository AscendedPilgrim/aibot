from functions.get_file_content import get_file_content

print(f'Result for current directory:')
content = get_file_content('calculator', 'lorem.txt')
print(f'Content length: {len(content)}')

print(f'Result for main.py')
content = get_file_content("calculator", "main.py")
print(content)

print(f'Result for calculator.py')
content = get_file_content("calculator", "pkg/calculator.py")
print(content)

print(f'Result for bin/cat')
content = get_file_content("calculator", "/bin/cat")
print(content)

print(f'Result for does_not_exist.py')
content = get_file_content("calculator", "pkg/does_not_exist.py")
print(content)