from pydantic import BaseModel, Field
from datetime import datetime

class WatchlistCreate(BaseModel):
    tmdb_movie_id: int = Field(..., description='Список фильмов')

class WatchlistRead(BaseModel):
    id: int
    tmdb_movie_id: int
    added_at: datetime