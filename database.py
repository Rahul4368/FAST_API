from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base

db_url = "postgresql://postgres:Rahul2002%40@localhost:5432/QuizApplicationYT"

engine = create_engine(db_url)

Session = sessionmaker(autocommit=False,autoflush=False,bind=engine)
Base = declarative_base()