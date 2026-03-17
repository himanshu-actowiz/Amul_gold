import mysql.connector


def make_connection():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='actowiz',
        database='Amul_milk'
    )
    return conn

def create_table(table_name: str):

    create_query = f'''
    CREATE TABLE IF NOT EXISTS {table_name}(
id INT AUTO_INCREMENT PRIMARY KEY,

    brand VARCHAR(100),
    name VARCHAR(255),
    description TEXT,
    sku VARCHAR(100),
    category VARCHAR(100),

    rating FLOAT,
    review_count INT,
    rating_count INT,
    rating_type VARCHAR(50),

    price DECIMAL(10,2),
    price_currency VARCHAR(10),
    availability VARCHAR(255),
    item_condition VARCHAR(255),

    country VARCHAR(10),
    return_description TEXT,

    img JSON

    )
    '''

    conn = make_connection()
    cursor = conn.cursor()

    cursor.execute(create_query)

    conn.commit()
    conn.close()

def insert_into_db(table_name: str, data: dict):
    cols = ",".join(list(data.keys()))
    vals = "".join([len(data.keys()) * '%s,']).strip(',')
    q = f"""INSERT INTO {table_name} ({cols}) VALUES ({vals})"""
    conn = make_connection()
    cursor = conn.cursor()
    cursor.execute(q, tuple(data.values()))
    conn.commit()
