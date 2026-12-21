import mysql.connector as c
conn = c.connect(
    host = 'localhost', 
    user = 'root',
    password = 'Omkar@1404',
    database = 'FBS'
)

cur = conn.cursor()
# *  For queries like create database/table we dont need to use the conn.commit 
# ! Below is the example
# cur.execute("Create table students(stu_id int primary key, stu_name varchar(150), marks int)")
# cur.execute("show tables")
# for i in cur:
#     print(i)
# cur.execute("select*from students")
# d = cur.fetchall()
# for i in d:
#     print(i)
# !-----------------------------------------------------------------
#* For queries like insert, update, delete we have to use the conn.commit to make it happen
# ! Below is the example
# cur.executemany("insert into students values(%s, %s, %s)", [(1, "Ratan", 74), (2, "Kundan", 89), (3, "Tanay", 85), (4, "Rajesh", 98)])
# conn.commit()

# cur.execute("update students set stu_name = %s where stu_id = %s", ("Santosh", 3))
# conn.commit()

# cur.execute("delete from students where stu_id = %s", (3,))
# conn.commit()
# !-----------------------------------------------------------------