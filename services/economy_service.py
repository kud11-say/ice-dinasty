from sqlalchemy import select
from database.models import User
from database.session import AsyncSessionLocal

async def add_balance(tg_id: int, delta: int) -> int:
    async with AsyncSessionLocal() as session:
        res = await session.execute(select(User).where(User.tg_id == tg_id))
        user = res.scalar_one_or_none()
        if not user:
            return 0
        user.balance = max(0, user.balance + delta)
        await session.commit()
        return user.balance
