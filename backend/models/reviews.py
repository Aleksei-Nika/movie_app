from sqlalchemy import Integer, ForeignKey, DateTime, CheckConstraint, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from ..db.session import Base
from datetime import datetime

class Review(Base):
    __tablename__= 'reviews'
    
    # поля
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey('users.id', ondelete='CASCADE'))
    tmdb_movie_id: Mapped[int] = mapped_column(Integer, index=True, nullable=False)
    rating: Mapped[int] = mapped_column(Integer, nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    
    #связи
    user: Mapped['User'] = relationship('User', back_populates='reviews')
    
    # условие для поля rating
    __table_args__ = (CheckConstraint('rating >=1 AND rating <=10', name = 'check_rating_range'),)
    