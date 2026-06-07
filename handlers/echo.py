from aiogram import Router, types, F
from aiogram.filters.command import Command
from services.chat_gpt import ChatGPTService


router = Router()


# /echo
@router.message(F.text)
async def echo(message: types.Message, chat_gpt_service: ChatGPTService):
    # print(message.text)
    # print(type(message.text))
    if message.text == "/stop":
        await message.answer("Do you want to quite?")
    elif "stop" in message.text:
        await message.answer("The program is ending!")
    else:
        role_text = """You are a great assistant in telegram bot! If you have a question about the dogs or puppies please describe in details how to treat animals in the correct way"""
        answer = await chat_gpt_service.ask(
            user_text=message.text,
            role_text=role_text,
        )
        await message.answer(f"Your answer is {answer}!")



# F-это фильтр, позволяет обрабатывать сообщение которое пришло от пользователя
# @router.message(F.photo)
# @router.message(F.video)
# @router.message(F.voice)

