f=open("file.txt","r+")
content=f.read()
print(content)
f.write("hi\n")
f.close()

