from aiogram import Router, types
from aiogram.filters.command import Command
from pyexpat.errors import messages

from keyboards.keyboards import kb1, kb2
from keyboards.inline_keboard import inline_keyboard
from utils.random_french_bulldog_puppies import puppies


router = Router()


# /start
@router.message(Command("start"))
async def command_start(message: types.Message):
    # print(message)
    await message.answer(f"Hello, {message.chat.first_name}!", reply_markup=inline_keyboard)


# /info
@router.message(Command("info"))
async def command_info(message: types.Message):
    await message.answer("This is bot with ChatGPT!", reply_markup=kb2)


# /puppies
@router.message(Command("puppies"))
async def command_puppies(message: types.Message):
    image_puppies = puppies()
    # print(image_puppies)
    await message.answer_photo(image_puppies)
    await message.answer(f"Is he cute? Like or Dislike?")
    print(f"Your answer is {message.answer}!")








