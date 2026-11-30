from sqlalchemy import create_engine
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy import Column, String, DateTime, ForeignKey, Text
import uuid
SQLALCHEMY_DATABASE_URL = "sqlite:///./school_py.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args = {
        "check_same_thread": False
    }
)

SessionLocal = sessionmaker(autocommit= False, autoFlush = False, bind = engine)

class Base(DeclarativeBase):
    pass
class EmployeeEntity(Base):
    __tablename__ = "employees"

    employee_id = Column(UUID(as_uuid=True), primary_key=True, default = uuid.uuid4)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable = False)
    title = Column(String)
    department = Column(String)
    
SessionLocal = sessionmaker(autocommit = False, autoflush= False, bind=engine)
async def create_db_and_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
        
async def get_async_session():
    async with async_sessionmaker() as session:
        yield session

async def get_school_db():
    with SessionLocal() as db:
        yield db
