from fastapi import Request, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from ..db.session import get_db
from ..models.users import User

async def get_current_user(
    request: Request,
    db: AsyncSession = Depends(get_db())
) -> User:
    user_id = int(request.cookies.get('user_id'))
    
    if not user_id:
        raise HTTPException(status_code=401, detail='Coockies не найдены')
    
    result = await db.execute(
        select(User).where(User.id == user_id)
    )
    
    user = result.scalar()
    
    if not user:
        raise HTTPException(status_code=401, detail='User не найден')
    
    return user