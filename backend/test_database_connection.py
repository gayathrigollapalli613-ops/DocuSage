from sqlalchemy import text

from app.core.database import engine


try:
    with engine.connect() as connection:

        # Check database connection
        result = connection.execute(
            text("SELECT DATABASE(), VERSION()")
        )

        database_name, database_version = result.fetchone()

        print("Database connection successful!")
        print("Database:", database_name)
        print("Database version:", database_version)

        # Verify our tables
        tables = connection.execute(
            text("SHOW TABLES")
        ).fetchall()

        print("\nAvailable tables:")

        for table in tables:
            print("-", table[0])

        table_names = {table[0] for table in tables}

        assert "documents" in table_names
        assert "document_chunks" in table_names

        print("\nBoth DocuSage tables verified!")


except Exception:
    print("Database connection or verification failed.")
    raise

finally:
    engine.dispose()