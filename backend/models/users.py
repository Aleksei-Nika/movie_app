from sqlalchemy import Integer, String, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from ..db.session import Base
from datetime import datetime

class User(Base):
    __tablename__ = 'users'
    
    # поля
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String, unique=True, index=True, nullable=False)
    email: Mapped[str] = mapped_column(String, unique=True, index=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(String, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    
    #связи
    watchLists: Mapped[list['WatchList']] = relationship('WatchList', back_populates='user')
    reviews: Mapped[list['Review']] = relationship('Review', back_populates='user')  
    