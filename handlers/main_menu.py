from aiogram import Router, F
from aiogram.types import CallbackQuery
from services.energy_service import refresh_energy, spend_energy
from services.match_engine import simulate_match
from services.economy_service import add_balance
from services.card_service import open_pack
from services.story_engine import advance_story
from keyboards.builders import main_menu_keyboard

router = Router()

@router.callback_query(F.data == "menu:profile")
async def on_profile(callback: CallbackQuery) -> None:
    user = await refresh_energy(callback.from_user.id)
    if not user:
        await callback.answer("Профиль не найден", show_alert=True)
        return
    text = (
        f"Ник: {user.nickname or '—'}\n"
        f"Клуб: {user.club_key or 'не выбран'}\n"
        f"Энергия: {user.energy}/{user.max_energy}\n"
        f"Баланс: {user.balance} ₽"
    )
    await callback.message.edit_text(text, reply_markup=main_menu_keyboard())
    await callback.answer()

@router.callback_query(F.data == "menu:match")
async def on_match(callback: CallbackQuery) -> None:
    ok, energy_left = await spend_energy(callback.from_user.id, 20)
    if not ok:
        await callback.answer(f"Недостаточно энергии ({energy_left}/20)", show_alert=True)
        return
    res = simulate_match(overall=74)
    new_bal = await add_balance(callback.from_user.id, res["reward"])
    outcome = "Победа" if res["won"] else "Поражение"
    await callback.message.edit_text(
        f"{outcome}! Счёт: {res['score']}\nНаграда: +{res['reward']} ₽ (баланс: {new_bal} ₽)\nЭнергия: {energy_left}",
        reply_markup=main_menu_keyboard(),
    )
    await callback.answer()

@router.callback_query(F.data == "menu:pack")
async def on_pack(callback: CallbackQuery) -> None:
    ok, msg = await open_pack(callback.from_user.id, cost=300)
    await callback.message.edit_text(msg, reply_markup=main_menu_keyboard())
    await callback.answer()

@router.callback_query(F.data == "menu:story")
async def on_story(callback: CallbackQuery) -> None:
    text, _ = await advance_story(callback.from_user.id, "a")
    await callback.message.edit_text(text, reply_markup=main_menu_keyboard())
    await callback.answer()
