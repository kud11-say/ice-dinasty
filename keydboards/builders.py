from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def clubs_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Уральский Лёд (ВХЛ)", callback_data="club:ural_ice")],
        [InlineKeyboardButton(text="Невский Шторм (ВХЛ)", callback_data="club:neva_storm")],
        [InlineKeyboardButton(text="Волжская Искра (ВХЛ)", callback_data="club:volga_spark")],
    ])

def main_menu_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Кабинет спортдира (Сюжет)", callback_data="menu:story")],
        [InlineKeyboardButton(text="Товарный матч (-20 ⚡)", callback_data="menu:match")],
        [InlineKeyboardButton(text="Открыть пак (300 ₽)", callback_data="menu:pack")],
        [InlineKeyboardButton(text="Профиль и энергия", callback_data="menu:profile")],
    ])

def admin_keyboard(is_owner: bool) -> InlineKeyboardMarkup:
    rows = [
        [InlineKeyboardButton(text="Создать снапшот БД", callback_data="adm:snap")],
        [InlineKeyboardButton(text="Статистика игроков", callback_data="adm:stats")],
    ]
    if is_owner:
        rows.append([InlineKeyboardButton(text="Откатить БД (Owner)", callback_data="adm:rollback")])
    return InlineKeyboardMarkup(inline_keyboard=rows)
