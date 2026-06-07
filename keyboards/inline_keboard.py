from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


inline_button_gpt = InlineKeyboardButton(text="GPT chat", callback_data="gpt_help")
inline_button_ya = InlineKeyboardButton(text="Yandex", callback_data="yandex_help")
inline_button_youtube = InlineKeyboardButton(text="Youtube", callback_data="youtube_help")
inline_button_google = InlineKeyboardButton(text="Google", callback_data="google_help")


inline_keyboard = InlineKeyboardMarkup(inline_keyboard=[[inline_button_gpt, inline_button_ya, inline_button_youtube, inline_button_google]])