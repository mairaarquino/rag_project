
from src.database.connection import get_connection


def main():
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("SELECT version();")
            result = cursor.fetchone()

            print("Conexão estabelecida!")
            print(result[0])


if __name__ == "__main__":
    main()
