'''file = open('file.txt' , 'w')
file.write("Hello, world! I’ll be the best DevOps engineer one day!")
file.close()'''

file = open('file.txt', 'r')
content = file.read()
print(content)

file.close()