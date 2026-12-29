from sqlmodel import Session, create_engine

DATABASE_URL = (
    "mssql+pyodbc://@localhost/death"
    "?driver=ODBC+Driver+17+for+SQL+Server"
    "&trusted_connection=yes"
)

engine = create_engine(DATABASE_URL)


def get_session():
    with Session(engine) as session:
        yield session