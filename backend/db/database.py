import os
from typing import Iterator, Annotated

from dotenv import load_dotenv
from fastapi import Depends
from sqlmodel import create_engine, SQLModel, Session

load_dotenv()
DATABASE_URL = os.environ["DATABASE_URL"]

engine = create_engine("postgresql+psycopg://appuser:secret@localhost:5433/appdb",
    echo=True, pool_pre_ping=True)

def create_db_and_tables() -> None:
    SQLModel.metadata.create_all(engine)


def get_session() -> Iterator[Session]:
    with Session(engine) as session:
        yield session

SessionDep = Annotated[Session, Depends(get_session)]