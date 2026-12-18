import json
import os
import random
from sqlalchemy import select
from database.models import Card, User, UserCard
from database.session import AsyncSessionLocal

SEED_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "cards_seed.json")

async def seed_cards_if_empty() -> None:
    async with AsyncSessionLocal() as session:
        res = await session.execute(select(Card))
        if res.first():
            return
        with open(SEED_PATH, "r", encoding="utf-8") as f:
            items = json.load(f)
        for item in items:
            session.add(Card(**item))
        await session.commit()

async def open_pack(tg_id: int, cost: int = 300) -> tuple[bool, str]:
    await seed_cards_if_empty()
    async with AsyncSessionLocal() as session:
        u_res = await session.execute(select(User).where(User.tg_id == tg_id))
        user = u_res.scalar_one_or_none()
        if not user or user.balance < cost:
            return False, "Недостаточно средств для открытия пака (нужно 300)."
        user.balance -= cost

        c_res = await session.execute(select(Card))
        cards = c_res.scalars().all()
        if not cards:
            return False, "Каталог карточек пуст."
        picked = random.choice(cards)

        uc_res = await session.execute(
            select(UserCard).where(UserCard.user_id == user.id, UserCard.card_id == picked.id)
        )
        uc = uc_res.scalar_one_or_none()
        if uc:
            uc.quantity += 1
        else:
            session.add(UserCard(user_id=user.id, card_id=picked.id, quantity=1))
        await session.commit()
        return True, f"Выпала карточка: {picked.name} ({picked.position}, OVR {picked.overall})"
