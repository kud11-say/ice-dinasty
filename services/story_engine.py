import json
import os
from sqlalchemy import select
from database.models import User
from database.session import AsyncSessionLocal

DATA_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "chapter_1_vhl.json")

def load_chapter() -> dict:
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

async def advance_story(tg_id: int, choice_key: str) -> tuple[str, list[tuple[str, str]]]:
    chapter = load_chapter()
    nodes = chapter.get("nodes", {})
    async with AsyncSessionLocal() as session:
        res = await session.execute(select(User).where(User.tg_id == tg_id))
        user = res.scalar_one_or_none()
        current_id = user.story_node if user else "intro"
        current = nodes.get(current_id, nodes.get("intro", {}))
        next_id = current.get("choices", {}).get(choice_key, current_id)
        if user:
            user.story_node = next_id
            await session.commit()
        node = nodes.get(next_id, {"text": "Глава 1 завершена.", "choices": {}})
        choices = [(k, f"Вариант {k}") for k in node.get("choices", {}).keys()]
        return node.get("text", ""), choices
