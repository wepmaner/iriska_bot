from aiogram.filters.callback_data import CallbackData

class Chatsettings(CallbackData, prefix="chatsettings"):
    user_id: int
    action: str
    type: str = 'none'
