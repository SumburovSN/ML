import sqlite3

def db_connect():
    conn = sqlite3.connect('full_join.db')
    cursor = conn.cursor()
    return cursor, conn

def db_populate(cursor, conn):
    try:
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS first (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                score INTEGER NOT NULL)
        ''')
        conn.commit() # Save changes
        print("Table 'applicant' created successfully.")
    except sqlite3.Error as e:
        print(f"Error creating table: {e}")

    try:
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS second (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                score INTEGER NOT NULL)
        ''')
        conn.commit() # Save changes
        print("Table 'applicant' created successfully.")
    except sqlite3.Error as e:
        print(f"Error creating table: {e}")


    data_to_insert = [i for i in range(1, 31)]
    data_as_tuples = [(score,) for score in data_to_insert]

    try:
        sql = "INSERT INTO first (score) VALUES (?)"

        cursor.executemany(sql, data_as_tuples)
        conn.commit()
        print("Data inserted in first successfully.")
    except sqlite3.Error as e:
        print(f"Error inserting data in first: {e}")

    data_to_insert = [i for i in range(31, 51)]
    data_as_tuples = [(score,) for score in data_to_insert]

    try:
        sql = "INSERT INTO second (score) VALUES (?)"

        cursor.executemany(sql, data_as_tuples)
        conn.commit()
        print("Data inserted in second successfully.")
    except sqlite3.Error as e:
        print(f"Error inserting data in second: {e}")

def db_show_first(cursor):
    print("\nFetching from first:")
    cursor.execute("SELECT * FROM first")
    rows = cursor.fetchall()
    for row in rows:
        print(f"ID: {row[0]}, Score: {row[1]}")

def db_show_second(cursor):
    print("\nFetching from second:")
    cursor.execute("SELECT * FROM second")
    rows = cursor.fetchall()
    for row in rows:
        print(f"ID: {row[0]}, Score: {row[1]}")

def db_show_full_join(cursor):
    print("\nFetching from full join:")
    cursor.execute('''
    SELECT first.id, first.score, second.id, ROW_NUMBER() OVER (ORDER BY first.id DESC) AS rank  
    FROM first
    FULL JOIN second
    ON first.score = second.score
    '''
    )
    rows = cursor.fetchall()
    for row in rows:
        print(f"1.ID: {row[0]}, Score: {row[1]}, 2.ID: {row[2]}, rank: {row[3]}")


cursor, conn = db_connect()
# db_populate(cursor, conn)
# db_show_first(cursor)
# db_show_second(cursor)
db_show_full_join(cursor)

