from aiogram import Router, F
from aiogram.types import CallbackQuery
from services.player_service import set_club, CLUBS
from keyboards.builders import main_menu_keyboard

router = Router()

@router.callback_query(F.data.startswith("club:"))
async def on_club_selected(callback: CallbackQuery) -> None:
    club_key = callback.data.split(":", 1)[1]
    club_name = CLUBS.get(club_key, "Клуб ВХЛ")
    await set_club(callback.from_user.id, club_key)
    await callback.message.edit_text(
        f"Вы возглавили клуб «{club_name}». Добро пожаловать в главное меню!",
        reply_markup=main_menu_keyboard(),
    )
    await callback.answer()
