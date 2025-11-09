from sqlalchemy import create_engine
import pandas as pd

def load_to_postgres(df, table_name):
    # Database credentials
    DB_USER = "postgres"
    DB_PASSWORD = "postgres"
    DB_HOST = "localhost"
    DB_PORT = "5432"
    DB_NAME = "interview_prac"

    # Create SQLAlchemy engine
    engine = create_engine(
        f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )

    # Table name in PostgreSQL
    table_name = "covid_daily_data"
    df.to_sql(table_name, engine, if_exists='replace', index=False)
    print(f"Loaded {len(df)} rows into {table_name}")

if __name__ == "__main__":
    df = pd.read_csv("data/covid_transformed.csv")
    load_to_postgres(df, "covid_daily_data")
    print("Data loaded successfully!")


