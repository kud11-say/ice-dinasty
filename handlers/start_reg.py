from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from services.player_service import get_or_create_user, set_nickname
from keyboards.builders import clubs_keyboard

router = Router()

class RegStates(StatesGroup):
    waiting_nickname = State()

@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext) -> None:
    user = await get_or_create_user(message.from_user.id, message.from_user.username)
    if user.is_banned:
        await message.answer("Доступ к боту ограничен.")
        return
    if not user.nickname:
        await state.set_state(RegStates.waiting_nickname)
        await message.answer(
            "Добро пожаловать в «Айс-династия» (Beta v0.1)!\n"
            "Введите ваш игровой никнейм:"
        )
        return
    await message.answer(
        f"С возвращением, {user.nickname}! Выберите клуб ВХЛ:",
        reply_markup=clubs_keyboard(),
    )

@router.message(RegStates.waiting_nickname, F.text)
async def process_nickname(message: Message, state: FSMContext) -> None:
    await set_nickname(message.from_user.id, message.text.strip())
    await state.clear()
    await message.answer("Никнейм сохранён! Теперь выберите клуб ВХЛ:", reply_markup=clubs_keyboard())
