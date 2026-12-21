import mysql.connector as c
con = c.connect(
    host = 'localhost',
    user = 'root', 
    password = 'Omkar@1404',
    database = "FBS"
)
if con.is_connected():
    print("done")
else: 
    print("Not done")
cur = con.cursor()
# cur.execute("create database FBS")
# cur.execute("create table Emp(eid int, name varchar(20))")
# cur.execute("show tables")
# for i in cur:
#     print(i)
# qur = "insert into Emp values(%s, %s)"
# value = (1, "Virat")
# # cur.execute(qur, value)
# values = [(2, "Raj"), (3, "Somraj"), (4, "Rajesh")]
# cur.executemany(qur, values)
# con.commit()
# print(cur.rowcount, "row is affected")

# cur.execute("select*from emp")
# # d = cur.fetchone()
# # d = cur.fetchmany()
# d = cur.fetchall()
# for i in d:
#     print(i)


q = 'update emp set name = %s where eid = %s'
cur.execute(q, ("Kumar", 1))
print(cur.rowcount, "rows are affected")
con.commit()