from pydantic import BaseModel, Field
from datetime import datetime
from typing import List
    
class MovieShorts(BaseModel):
    id: int
    title: str = Field(..., description='Название фильма')
    poster_path: str = Field(..., description='адрес постера')
    release_data: datetime = Field(..., description='Дата релиза фильма')
    vote_average: float = Field(..., description='Рейтинг фильма')

class MovieDetail(MovieShorts):
    overview: str = Field(..., description='Описание фильма')
    cast: List[str] = Field(..., description='Актерский состав')
    