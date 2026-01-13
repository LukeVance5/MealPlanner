from sqlmodel import create_engine, SQLModel, Session

sqlite_url = "sqlite:///./recipes.db"
engine = create_engine(sqlite_url, echo=True) # echo=True shows SQL logs in terminal

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session