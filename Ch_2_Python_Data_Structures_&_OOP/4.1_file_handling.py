'''
types of files for input

1.text file - '12345' as a sequence of characters
2.binary file - '12345' as a sequence of bytes

Types of file to deal with 

1.text file - .txt, .csv, .json, .xml (text-based formats)
2.binary file - .jpg, .png, .mp3, .mp4, .exe (binary formats)

How file handling operation are performed in most programming languages
1. open the file
2. perform read/write operation
3. close the file



# if the file does not exist then it will be created
f = open('txt_file/sample.txt', 'w')  # open the file in read mode
f.write('Hello World')  # write to the file
f.close()  # close the file
# since the file is closed now we can not perform any operation on the file


#writing multiple lines to a file
f = open('txt_file/sample.txt', 'w')  # open the file in write mode 
f.write('Hello World\n')  # write to the file
f.write('This is a sample text file\n')  # write to the file
f.write('This file is used to demonstrate file handling in Python\n')  # write to the file
f.close()   # close the files


#if the file alredy exists then it will be overwritten
f = open('txt_file/sample.txt', 'w')  # open the file in write mode
f.write("hey there i am here to overwrite the existing file\n")  # write to the file
f.write('This is a sample text file\n')  # write to the file
f.write('This file is used to demonstrate file handling in Python\n')  # write to the file
f.close()  # close the file

# how exactly open() works?
# open() function takes two arguments, the first argument is the name of the file and the second argument is the mode in which the file is to be opened. The mode can be 'r' for read, 'w' for write, 'a' for append, 'x' for exclusive creation, 'b' for binary mode, 't' for text mode, '+' for updating (reading and writing).

#write line by line to a file by passing items of a list to writelines() method
L = ['hello\n', 'utsav\n', 'how is you life going on?\n']

f = open('./txt_file/1.1_sample.txt', 'w')  # open the file in write mode
f.writelines(L)  # write the list to the file

# reading from a file
f = open('./txt_file/1.1_sample.txt', 'r')  # open the file in read mode
a = f.read()  # read the entire file and print it
print(a)
f.close()  # close the file

#reading up to n characters from a file
f = open('./txt_file/1.1_sample.txt', 'r')  # open the file in read mode
a = f.read(10)  # read the first 10 characters from the file
print(a)
f.close()  # close the file

'''

#readline by line from a file 
f = open('./txt_file/1.1_sample.txt', 'r')  # open the file in read mode
print(f.readline(),end='')        # read the first line from the file
print(f.readline(),end='')        # read the second line from the file
print(f.readline(),end='')        # read the third line from the file   


# reading entire using readline
f = open('./txt_file/1.1_sample.txt','r')

while True:

  data = f.readline()

  if data == '':
    break
  else:
    print(data,end='')

f.close()