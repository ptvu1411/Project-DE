import psycopg2
connection = psycopg2.connect(
    host="localhost",
    database="practice",
    user="postgres",
    password="tuongvu2005"
)
print("Connected to the database successfully!")
cursor = connection.cursor()
cursor.execute("SELECT *from employees order by id;")
rows = cursor.fetchall()
for row in rows:
    print(row)