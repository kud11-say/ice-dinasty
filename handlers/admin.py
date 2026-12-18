from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from sqlalchemy import select, func
from config import ADMIN_IDS, OWNER_ID
from database.models import User
from database.session import AsyncSessionLocal
from database.snapshots import create_snapshot, rollback_latest_snapshot
from services.player_service import set_ban
from keyboards.builders import admin_keyboard

router = Router()

@router.message(Command("admin_panel"))
async def cmd_admin_panel(message: Message) -> None:
    uid = message.from_user.id
    if uid not in ADMIN_IDS and uid != OWNER_ID:
        return
    is_owner = uid == OWNER_ID
    await message.answer(
        "Панель управления «Айс-династия»:",
        reply_markup=admin_keyboard(is_owner),
    )

@router.message(Command("ban"))
async def cmd_ban(message: Message) -> None:
    if message.from_user.id not in ADMIN_IDS and message.from_user.id != OWNER_ID:
        return
    parts = (message.text or "").split()
    if len(parts) < 2 or not parts[1].isdigit():
        await message.answer("Использование: /ban <tg_id>")
        return
    target = int(parts[1])
    ok = await set_ban(message.from_user.id, target, True)
    await message.answer("Игрок заблокирован." if ok else "Игрок не найден.")

@router.message(Command("unban"))
async def cmd_unban(message: Message) -> None:
    if message.from_user.id not in ADMIN_IDS and message.from_user.id != OWNER_ID:
        return
    parts = (message.text or "").split()
    if len(parts) < 2 or not parts[1].isdigit():
        await message.answer("Использование: /unban <tg_id>")
        return
    target = int(parts[1])
    ok = await set_ban(message.from_user.id, target, False)
    await message.answer("Игрок разблокирован." if ok else "Игрок не найден.")

@router.callback_query(F.data == "adm:snap")
async def on_snap(callback: CallbackQuery) -> None:
    if callback.from_user.id not in ADMIN_IDS and callback.from_user.id != OWNER_ID:
        await callback.answer("Нет прав", show_alert=True)
        return
    path = create_snapshot()
    await callback.message.answer(f"Снапшот создан: {path}")
    await callback.answer()

@router.callback_query(F.data == "adm:rollback")
async def on_rollback(callback: CallbackQuery) -> None:
    if callback.from_user.id != OWNER_ID:
        await callback.answer("Только для владельца", show_alert=True)
        return
    restored = rollback_latest_snapshot()
    await callback.message.answer(f"Откат выполнен: {restored}" if restored else "Снапшотов нет.")
    await callback.answer()

@router.callback_query(F.data == "adm:stats")
async def on_stats(callback: CallbackQuery) -> None:
    if callback.from_user.id not in ADMIN_IDS and callback.from_user.id != OWNER_ID:
        await callback.answer("Нет прав", show_alert=True)
        return
    async with AsyncSessionLocal() as session:
        res = await session.execute(select(func.count(User.id)))
        count = res.scalar() or 0
    await callback.message.answer(f"Всего игроков в БД: {count}")
    await callback.answer()
