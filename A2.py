file_read = open('Codingal.txt','r')
print("File in read mode -")
print(file_read.read())
file_read.close()

file_write = open('Codingal.txt',"w")
file_write.write(" i am overwriting the content")
file_write.write("\n HI am am Penguin. I am 1 yr . old")
file_write.close()

file_append = open('Codingal.txt',"a")

file_append.write("\n File in append mode ....")
file_append.write("Hi i am penguin i am 2 yr old")
file_append.close()