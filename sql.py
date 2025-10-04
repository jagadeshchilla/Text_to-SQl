import sqlite3

### connect tot the database
connection=sqlite3.connect("students.db")

### create a cursor object
cursor=connection.cursor()
### create a table
table_info="""
CREATE TABLE STUDENT(NAME VARCHAR(25),CLASS VARCHAR(25),SECTION VARCHAR(25),MARKS INT)
"""
cursor.execute(table_info)

### insert data into the table
data="""
INSERT INTO STUDENT(NAME,CLASS,SECTION,MARKS) VALUES('Jagadesh','Data Science','A',90);
INSERT INTO STUDENT(NAME,CLASS,SECTION,MARKS) VALUES('John','Data Analytics','B',85);
INSERT INTO STUDENT(NAME,CLASS,SECTION,MARKS) VALUES('James','Data Engineering','C',95);
INSERT INTO STUDENT(NAME,CLASS,SECTION,MARKS) VALUES('Bob','Data Visualization','D',95);
INSERT INTO STUDENT(NAME,CLASS,SECTION,MARKS) VALUES('Mike','Data Analysis','E',95);
"""
cursor.executescript(data)
print("Data inserted successfully")

### display the inserted data
cursor.execute("SELECT * FROM STUDENT")
rows = cursor.fetchall()
print("\nStudent data:")
for row in rows:
    print(row)

### close the connection
connection.commit()
connection.close()
