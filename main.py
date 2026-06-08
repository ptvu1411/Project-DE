from matplotlib.pylab import integer
import psycopg2
from fastapi import FastAPI
from pydantic import BaseModel



connection = psycopg2.connect(
    host="localhost",
    database="practice",
    user="postgres",
    password="tuongvu2005"
)
app = FastAPI()
@app.delete("/employees/{id}")
def delete_employee(id: int):
    cursor = connection.cursor()
    cursor.execute("delete from employees where id=%s", (id,))
    connection.commit()
    return {"message": "Employee deleted successfully"}