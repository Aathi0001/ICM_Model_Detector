import mysql.connector
from mysql.connector import Error

# Function to create tables
def create_tables(connection):
    try:
        cursor = connection.cursor()

        # Create the "Place" table
        create_place_table = """
        CREATE TABLE Place (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            image LONGBLOB NOT NULL,
            des TEXT NOT NULL
        );
        """
        cursor.execute(create_place_table)

        # Create the "Comment" table with a foreign key reference to "Place"
        create_comment_table = """
        CREATE TABLE Comment (
            id INT AUTO_INCREMENT PRIMARY KEY,
            text TEXT,
            place_id INT,
            FOREIGN KEY (place_id) REFERENCES Place(id)
        );
        """
        cursor.execute(create_comment_table)

        # Create the "messages" table
        create_messages_table = """
        CREATE TABLE messages (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            message TEXT NOT NULL
        );
        """
        cursor.execute(create_messages_table)

        connection.commit()

    except Error as e:
        print(f"Error: {e}")

# Connect to the MySQL database
try:
    connection = mysql.connector.connect(
        host='localhost',
        database='file',
        user='root',
        password='Aathi@2003'     
    )

    if connection.is_connected():
        create_tables(connection)

except Error as e:
    print(f"Error: {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        connection.close()
