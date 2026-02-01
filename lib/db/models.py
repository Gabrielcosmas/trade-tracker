from sqlalchemy import Column, Integer, String, DateTime, create_engine, ForeignKey
from sqlalchemy.orm import declarative_base, relationship, sessionmaker
from datetime import datetime

Base = declarative_base()

# Database engine
engine = create_engine("sqlite:///trade_tracker.db", echo=True)
Session = sessionmaker(bind=engine)
session = Session()

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    trades = relationship("Trade", back_populates="student", cascade="all, delete-orphan")

    # ORM Methods
    @classmethod
    def create(cls, name, email):
        student = cls(name=name, email=email)
        session.add(student)
        session.commit()
        return student

    @classmethod
    def get_all(cls):
        return session.query(cls).all()

    @classmethod
    def find_by_id(cls, student_id):
        return session.query(cls).filter_by(id=student_id).first()

    @classmethod
    def delete(cls, student_id):
        student = cls.find_by_id(student_id)
        if student:
            session.delete(student)
            session.commit()
            return True
        return False

# Trade model 
class Trade(Base):
    __tablename__ = "trades"

    id = Column(Integer, primary_key=True)
    pair = Column(String, nullable=False)
    trade_type = Column(String, nullable=False)  # buy or sell
    entry = Column(String, nullable=False)
    exit = Column(String, nullable=False)
    result = Column(String)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)

    student = relationship("Student", back_populates="trades")

    # ORM Methods
    @classmethod
    def create(cls, pair, trade_type, entry, exit, result, student_id):
        trade = cls(pair=pair, trade_type=trade_type, entry=entry, exit=exit, result=result, student_id=student_id)
        session.add(trade)
        session.commit()
        return trade

    @classmethod
    def get_all(cls):
        return session.query(cls).all()

    @classmethod
    def find_by_id(cls, trade_id):
        return session.query(cls).filter_by(id=trade_id).first()

    @classmethod
    def delete(cls, trade_id):
        trade = cls.find_by_id(trade_id)
        if trade:
            session.delete(trade)
            session.commit()
            return True
        return False
