import sqlite3
from contextlib import contextmanager
from queries import *
class DB():
    def __init__(self, name='baza.db'):
        self.name = name

    @contextmanager
    def _get_connection(self):
        conn = sqlite3.connect(self.name)
        try:
            yield conn
        finally:
            conn.close()

    def execute(self, query):
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query)
            data = cursor.fetchall()
            conn.commit()
            return data

    def execute_data(self, query, data = None):
            query = query.replace('--', '')
            if type(data) == str:
                data = [data]
            with self._get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(query, data)
                data = cursor.fetchall()
                conn.commit()
                return data
if __name__ == "__main__":
    db = DB()
    db.execute(PRAGMA)
    db.execute(DROP+'test')
    db.execute(DROP+'voprosi')
    db.execute(DROP+'content')
    db.execute(CREATE_TEST)
    db.execute(CREATE_VOPROSI)
    db.execute(CREATE_CONTENT)
    for test in TESTS:
        db.execute_data(INSERT_TEST, test)
    for vopros in VOPROSI:
            db.execute_data(INSERT_VOPROSI, vopros)
    for content in CONTENT:
            db.execute_data(INSERT_CONTENT, content)
    result = db.execute(SELECT+'content')
    print(result)
    