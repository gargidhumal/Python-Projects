try:
    file=open("myfile.txt","x")
    print(file)
except Exception as e:
    print(e)

#ADD
with open("myfile.txt","a") as f:
    f.write("hello world\n")
    f.write("hello python\n")
    f.write("hello programming\n")
    print("data added successfully")


#read
with open("myfile.txt","r") as f:
    data=f.read()
    print(data)

#add data and keep existing data
with open("myfile.txt","a") as f:  #append mode
    f.write("hello c\n")
    f.write("hello c++\n")
    f.write("hello java\n")
)
