import sqlite3
import random

def db_connect():
    # 1. Connect to a database (or create it if it doesn't exist)
    #    Using ':memory:' creates an in-memory database, which is temporary.
    #    Replace with 'my_database.db' for a persistent file-based database.
    conn = sqlite3.connect('applicants.db')

    # 2. Create a cursor object to execute SQL commands
    cursor = conn.cursor()
    return cursor, conn

def db_populate(cursor, conn):
    # 3. Create a table
    try:
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS applicant (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                score INTEGER NOT NULL)
        ''')
        conn.commit() # Save changes
        print("Table 'applicant' created successfully.")
    except sqlite3.Error as e:
        print(f"Error creating table: {e}")

    # 4. Insert data
    # Список строк для вставки
    data_to_insert = [random.randint(1, 100) for _ in range(100)]
    # Для одной колонки каждый элемент должен быть кортежем с одним значением: [(1,), (2,), (3,), ...]
    data_as_tuples = [(score,) for score in data_to_insert]
    # data_to_insert = [
    #     (100),
    #     (1)
    # ]

    try:
        # Параметризованный запрос для вставки одной строки
        sql = "INSERT INTO applicant (score) VALUES (?)"
        print(sql)

        # Выполнение запроса для всех строк из списка
        cursor.executemany(sql, data_as_tuples)
        conn.commit()
        print("Data inserted successfully.")
    except sqlite3.Error as e:
        print(f"Error inserting data: {e}")

def db_get_all(cursor):
    # 5. Query data
    print("\nFetching all applicants:")
    cursor.execute("SELECT id, score FROM applicant")
    rows = cursor.fetchall()
    for row in rows:
        print(f"ID: {row[0]}, Score: {row[1]}")

def db_range_applicants(cursor, conn):
    print("\nAdding column range:")
    try:
        cursor.execute(f"PRAGMA table_info('applicant')")
        columns = cursor.fetchall()
        # Извлекаем имена колонок
        column_names = [col[1] for col in columns]  # col[1] содержит имя колонки
        if 'range' in column_names:
            print("Range уже существует")
        else:
            cursor.execute("ALTER TABLE applicant ADD range INTEGER")
            conn.commit() # Save changes
            print("Table 'applicant' altered successfully.")
    except sqlite3.Error as e:
        print(f"Error creating table: {e}")

    print("\nOrdering all applicants:")

    # cursor.execute("SELECT COUNT(*) AS [Number of records], score FROM applicant GROUP BY score")
    # cursor.execute('''
    # SELECT ROW_NUMBER() OVER (ORDER BY score DESC) AS rank, score, COUNT(*) AS count
    # FROM applicant
    # GROUP BY score
    # ORDER BY
    # score DESC
    # ''')
    # cursor.execute('''
    #     SELECT ROW_NUMBER() OVER (ORDER BY A.score DESC) AS A.rank, A.score, B.id, B.score
    #     FROM applicant A, applicant B
    #     WHERE A.score = B.score
    #     GROUP BY A.score
    #     ORDER BY A.score DESC
    #     ''')
    cursor.execute('''
        WITH RankData AS (
            SELECT
                ROW_NUMBER() OVER (ORDER BY score DESC) AS rank,
                score
            FROM applicant
            GROUP BY score
        )
        SELECT
            a.id,
            a.score,
            r.rank
        FROM applicant a
        LEFT JOIN RankData r ON a.score = r.score
        ORDER BY a.id;
    ''')

    # cursor.execute('''
    # SELECT ROW_NUMBER() OVER (ORDER BY score DESC) AS rank, score
    #         FROM applicant
    #         GROUP BY score
    #         ''')

    rows = cursor.fetchall()
    for row in rows:
        print(f"ID: {row[0]} Score: {row[1]} Rank: {row[2]}")
        # print(f"Rank: {row[0]} Score: {row[1]}")

cursor, conn = db_connect()
# db_get_all(cursor)

db_range_applicants(cursor, conn)
