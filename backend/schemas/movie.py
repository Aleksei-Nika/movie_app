from pydantic import BaseModel, EmailStr, Field
from datetime import datetime

class MoivieDetail(BaseModel):
    id: int
    title: str = Field(..., description='Название фильма')
    poster_path: str = Field(..., description='адрес постера')
    release_data: datetime = Field(..., description='Дата релиза фильма')
    vote_average: float = Field(..., description='Рейтинг фильма')
    overview: str = Field(..., description='Описание фильма')
    cast: List[str] = Field(..., description='Актерский состав')