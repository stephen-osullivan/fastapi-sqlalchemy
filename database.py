### DATABASE SETUP
from sqlalchemy import create_engine, Integer, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.orm import sessionmaker, Session

# DATABASE CONFIG
engine = create_engine(
    "sqlite:///users.db", connect_args={"check_same_thread": False} # sql db uses single thread
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class Base(DeclarativeBase):
    pass

# Database Model (table schema)
class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True) # auto incremenets
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    role: Mapped[str] = mapped_column(String(100), nullable=False)

# create
Base.metadata.create_all(engine)

# Dependency to get DB session for each request
def get_db():
    """
    Dependency to get DB session for each request
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
