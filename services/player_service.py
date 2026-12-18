from sqlalchemy import select
from config import ADMIN_IDS, OWNER_ID
from database.models import User, AuditLog
from database.session import AsyncSessionLocal

CLUBS = {
    "ural_ice": "Уральский Лёд (ВХЛ)",
    "neva_storm": "Невский Шторм (ВХЛ)",
    "volga_spark": "Волжская Искра (ВХЛ)",
}

async def get_or_create_user(tg_id: int, username: str | None) -> User:
    async with AsyncSessionLocal() as session:
        res = await session.execute(select(User).where(User.tg_id == tg_id))
        user = res.scalar_one_or_none()
        role = "owner" if tg_id == OWNER_ID else ("admin" if tg_id in ADMIN_IDS else "player")
        if not user:
            user = User(tg_id=tg_id, username=username, role=role)
            session.add(user)
            await session.commit()
            await session.refresh(user)
        elif user.role != role and role == "owner":
            user.role = role
            await session.commit()
        return user

async def set_nickname(tg_id: int, nickname: str) -> None:
    async with AsyncSessionLocal() as session:
        res = await session.execute(select(User).where(User.tg_id == tg_id))
        user = res.scalar_one_or_none()
        if user:
            user.nickname = nickname[:32]
            await session.commit()

async def set_club(tg_id: int, club_key: str) -> None:
    async with AsyncSessionLocal() as session:
        res = await session.execute(select(User).where(User.tg_id == tg_id))
        user = res.scalar_one_or_none()
        if user:
            user.club_key = club_key
            await session.commit()

async def set_ban(admin_tg_id: int, target_tg_id: int, banned: bool) -> bool:
    async with AsyncSessionLocal() as session:
        res = await session.execute(select(User).where(User.tg_id == target_tg_id))
        user = res.scalar_one_or_none()
        if not user:
            return False
        user.is_banned = banned
        session.add(AuditLog(
            admin_tg_id=admin_tg_id,
            action="ban" if banned else "unban",
            details=f"target={target_tg_id}",
        ))
        await session.commit()
        return True
