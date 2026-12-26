
from sqlalchemy import create_engine, text, URL


class ORMAdapter:

    def __init__(self, host, port, user, password, db_name):

        url = URL.create(
            "mysql+pymysql",
            username="root",
            password="root123",
            host="localhost",
            port=int(3307),
            database="student_db"
        )

        self.engine = create_engine(url)


        with self.engine.connect() as conn:
            print("Database Connected Successfully!")


    def create(self, sql):
        with self.engine.begin() as conn:
            conn.execute(text(sql))


    def read(self, sql):
        with self.engine.connect() as conn:
            return conn.execute(text(sql)).fetchall()


    def update(self, sql):
        with self.engine.begin() as conn:
            conn.execute(text(sql))


    def delete(self, sql):
        with self.engine.begin() as conn:
            conn.execute(text(sql))


    def close(self):
        self.engine.dispose()

db = ORMAdapter(
    host="localhost",
    port=3306,
    user="root",
    password="YOUR_PASSWORD",
    db_name="student_db"
)

print(db.query("SELECT * FROM students"))

db.close()
