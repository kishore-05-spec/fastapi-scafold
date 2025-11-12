import sqlmodel as sm
from fastapi import APIRouter, HTTPException

from src.infra.db.postgresql import AsyncSessionDep
from src.models.user import User, UserDetails

router = APIRouter(tags=["users"], prefix="/users")


@router.get("/{user_id}", response_model=UserDetails)
async def get_user_api(user_id: int, db: AsyncSessionDep):
    async with db.begin():
        result = await db.exec(sm.select(User).filter_by(id=user_id))
        user = result.first()

        if not user:
            raise HTTPException(
                status_code=404, detail=f"User with id {user_id} not found"
            )
        return user
