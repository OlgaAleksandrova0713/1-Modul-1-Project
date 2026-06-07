from aiogram import types


# Reply keyboard
button_1 = types.KeyboardButton(text="/start")
button_2 = types.KeyboardButton(text="/info")
button_3 = types.KeyboardButton(text="/puppies")
button_4 = types.KeyboardButton(text="/puppy")


# Cоздаём клавиатуру - список списков
keyboard_1 = [
    [button_1], [button_2], [button_3],
    [button_1], [button_2], [button_3],
    [button_1], [button_2], [button_3],
]

keyboard_2 = [
    [button_1, button_2, button_3, button_4]
]

# Cоздаём объект клавиатуры
kb1 = types.ReplyKeyboardMarkup(keyboard=keyboard_1, resize_keyboard=True)
kb2 = types.ReplyKeyboardMarkup(keyboard=keyboard_2, resize_keyboard=True)

