from functions.write_file import write_file

print(f'Result for lorem.txt')
print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))

print(f'Result for morelorem.txt')
print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))

print(f'Result for temp.txt')
print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))