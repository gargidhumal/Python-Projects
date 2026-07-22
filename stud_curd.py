import sqlite3

conn=sqlite3.connect('students.db')
cursor=conn.cursor()
#table
cursor.execute('''
        create table if not exists students(
            sid integer primary key,
            sname text not null,
            sage integer null
            )
            ''')   
print("created!")

#insert
#cursor.execute("insert into students(sid,sname,sage) values(?,?,?)",(1,'John',20))
conn.commit()
print("Data inserted!")

#user input
#sid=int(input("Enter student id:"))
#sname=input("Enter student name:")
#sage=int(input("Enter student age:"))

cursor.execute(
    "insert into students(sid,sname,sage) values(?,?,?)",
    (sid, sname, sage)
)
conn.commit()
print("Data inserted!")

#entire rows -->[()]
cursor.execute("select * from students")
rows=cursor.fetchall()
print(rows)
for r in rows:
    print(f"{r[0]}")

#single
sid=int(input("Enter student id:"))
cursor.execute("select * from students where sid=?",(sid,))
row=cursor.fetchone()
print(row)

#update
sid=int(input("Enter student id:"))
cursor.execute("select * from students where sid=?",(sid,))
row = cursor.fetchone()
print(row)

if sid==row[0]:
    newname = input("Enter new name: ")
    cursor.execute("UPDATE students SET sname=? WHERE sid=?",(newname, sid))
    conn.commit()
    print("Data updated!")
else:
    print("Student not found!")


#
cursor.execute("select name from students where age between 18 and 25")
rows=cursor.fetchall()
for r in rows:

#student management system add,update particular marks,....
#particular things cha update,read all records ani particular id(search)
