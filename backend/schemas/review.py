from pydantic import BaseModel, Field
from datetime import datetime
from typing import List
from user import UserRead

class ReviewCreate(BaseModel):
    tmdb_movie_id: int
    rating: int = Field(..., description='Рейтинг фильма')
    content: float = Field(..., description='Текст отзыва')
    author_username: UserRead = Field(..., description='Автор отзыва')
    created_at: datetime = Field(..., description='Дата отзыва')
    
class ReviewRead(ReviewCreate):
    pass