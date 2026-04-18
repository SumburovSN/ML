import sqlite3

def db_connect():
    conn = sqlite3.connect('purchase.db')
    cursor = conn.cursor()
    return cursor, conn

def db_populate(cursor, conn):
    try:
        cursor.execute('''        
        create table transactions
        (
            id integer,  -- ID транзакции
            account_id integer,  -- ID счета
            transaction_date date,  -- дата транзакции
            amount numeric(10,2), -- сумма транзакции
            type varchar(3) -- тип транзакции
        )''')
        conn.commit()
        cursor.execute('''
        create table account
        (
            id integer, -- ID счета
            client_id integer, -- ID клиента
            open_dt date, -- дата открытия счета
            close_dt date -- дата закрытия счета
        )''')
        conn.commit()
        print("Tables created successfully.")
    except sqlite3.Error as e:
        print(f"Error creating tables: {e}")

    data_account = [
        (1, 101, '2020-01-10', '2023-05-14'),
        (2, 102, '2021-02-18', None),
        (3, 103, '2019-11-03', '2024-04-22'),
        (4, 104, '2020-06-25', None),
        (5, 105, '2021-08-14', '2023-12-01'),
        (6, 106, '2022-03-09', None),
        (7, 107, '2018-09-30', '2022-07-15'),
        (8, 108, '2019-12-12', None),
        (9, 109, '2020-05-05', '2021-11-10'),
        (10, 110, '2021-04-17', None),
        (11, 111, '2022-02-01', None),
        (12, 112, '2019-07-19', '2020-10-30'),
        (13, 113, '2021-03-03', '2024-02-10'),
        (14, 114, '2020-12-20', None),
        (15, 115, '2023-01-01', None),
        (16, 116, '2020-09-15', '2023-03-27'),
        (17, 117, '2019-05-11', None),
        (18, 118, '2021-06-22', None),
        (19, 119, '2022-11-10', None),
        (20, 120, '2023-05-04', None)
    ]

    try:
        sql = "INSERT INTO account (id, client_id, open_dt, close_dt) VALUES (?, ?, ?, ?)"

        cursor.executemany(sql, data_account)
        conn.commit()
        print("Data inserted in account successfully.")
    except sqlite3.Error as e:
        print(f"Error inserting data in account: {e}")

    data_transactions = [
        (1, 1, '2023-01-10', 2500.00, 'DEP'),
        (2, 1, '2023-02-12', 1200.00, 'WDR'),
        (3, 2, '2023-04-05', 800.00, 'DEP'),
        (4, 2, '2023-07-15', 300.00, 'WDR'),
        (5, 3, '2024-01-09', 10000.00, 'DEP'),
        (6, 3, '2024-03-21', 1500.00, 'WDR'),
        (7, 4, '2022-11-10', 200.00, 'DEP'),
        (8, 5, '2023-06-30', 5000.00, 'DEP'),
        (9, 5, '2023-09-05', 700.00, 'WDR'),
        (10, 6, '2024-01-18', 850.00, 'DEP'),
        (11, 6, '2024-02-10', 250.00, 'WDR'),
        (12, 7, '2021-05-09', 3000.00, 'DEP'),
        (13, 7, '2022-01-19', 1000.00, 'WDR'),
        (14, 8, '2022-07-25', 12000.00, 'DEP'),
        (15, 8, '2023-03-11', 4000.00, 'WDR'),
        (16, 9, '2020-09-10', 900.00, 'DEP'),
        (17, 9, '2021-03-14', 200.00, 'WDR'),
        (18, 10, '2023-05-05', 6000.00, 'DEP'),
        (19, 10, '2023-06-18', 2500.00, 'WDR'),
        (20, 11, '2023-12-20', 100.00, 'DEP'),
        (21, 11, '2024-01-05', 50.00, 'WDR'),
        (22, 12, '2020-05-12', 400.00, 'DEP'),
        (23, 12, '2020-07-10', 100.00, 'WDR'),
        (24, 13, '2022-08-03', 9000.00, 'DEP'),
        (25, 13, '2024-01-15', 500.00, 'WDR'),
        (26, 14, '2023-03-30', 2500.00, 'DEP'),
        (27, 15, '2023-05-10', 10000.00, 'DEP'),
        (28, 15, '2023-09-01', 3000.00, 'WDR'),
        (29, 15, '2024-02-10', 2500.00, 'DEP'),
        (30, 16, '2022-05-14', 1200.00, 'DEP'),
        (31, 16, '2023-01-01', 800.00, 'WDR'),
        (32, 17, '2021-02-11', 1500.00, 'DEP'),
        (33, 17, '2023-05-30', 200.00, 'WDR'),
        (34, 18, '2023-04-12', 4000.00, 'DEP'),
        (35, 18, '2023-07-19', 1000.00, 'WDR'),
        (36, 19, '2023-11-11', 3500.00, 'DEP'),
        (37, 19, '2023-12-25', 1000.00, 'WDR'),
        (38, 20, '2024-03-05', 15000.00, 'DEP'),
        (39, 20, '2024-04-20', 5000.00, 'WDR'),
        (40, 4, '2023-10-22', 400.00, 'DEP'),
        (41, 4, '2024-01-15', 100.00, 'WDR'),
        (42, 2, '2023-08-25', 600.00, 'DEP'),
        (43, 2, '2023-10-10', 100.00, 'WDR'),
        (44, 10, '2024-02-01', 700.00, 'DEP'),
        (45, 11, '2024-03-03', 200.00, 'DEP'),
        (46, 6, '2024-04-01', 120.00, 'DEP'),
        (47, 5, '2023-10-17', 300.00, 'DEP'),
        (48, 8, '2023-06-20', 500.00, 'WDR'),
        (49, 3, '2023-11-29', 100.00, 'DEP'),
        (50, 9, '2021-05-09', 300.00, 'WDR')
    ]

    try:
        sql = "INSERT INTO transactions (id, account_id, transaction_date, amount, type) VALUES (?, ?, ?, ?, ?)"

        cursor.executemany(sql, data_transactions)
        conn.commit()
        print("Data inserted in transactions successfully.")
    except sqlite3.Error as e:
        print(f"Error inserting data in transactions: {e}")

def db_show_first(cursor):
    print("\nFetching from account:")
    cursor.execute("SELECT * FROM account")
    rows = cursor.fetchall()
    for row in rows:
        print(f"ID: {row[0]}, client_id: {row[1]}, open_dt: {row[2]}, close_dt: {row[3]}")

def db_show_second(cursor):
    print("\nFetching from transactions:")
    cursor.execute("SELECT * FROM transactions")
    rows = cursor.fetchall()
    for row in rows:
        print(f"ID: {row[0]}, account_id: {row[1]}, transaction_date: {row[2]}, amount: {row[3]}, type: {row[3]}")

def db_show_join(cursor):
    print("\nFetching from join:")
    # cursor.execute('''
    # SELECT transactions.id, account_id, transaction_date, sum(amount), client_id
    # FROM transactions
    # JOIN account
    # ON transactions.account_id = account.id
    # GROUP BY client_id
    # HAVING sum(amount) < 5000
    # '''
    # )
    cursor.execute('''
        SELECT client_id  
        FROM transactions
        JOIN account
        ON transactions.account_id = account.id
        WHERE transaction_date >= date('now', '-1 month')        
        AND type = 'WDR'        
        GROUP BY client_id
        HAVING sum(amount) < 5000
        '''
                   )
    rows = cursor.fetchall()
    for row in rows:
        # print(f"1.ID: {row[0]}, account_id: {row[1]}, transaction_date: {row[2]}, amount: {row[3]}, client_id: {row[4]}")
        # print(f"sum(amount): {row[0]}, client_id: {row[1]}")
        print(f"client_id: {row[0]}")

cursor, conn = db_connect()
# db_populate(cursor, conn)
# db_show_first(cursor)
# db_show_second(cursor)
db_show_join(cursor)