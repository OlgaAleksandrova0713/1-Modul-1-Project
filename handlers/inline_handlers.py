from aiogram import Router, types, F


router = Router()


@router.callback_query(F.data == "gpt_help")
async def callback_gpt_help(callback: types.CallbackQuery):
    await callback.message.answer("You choose GPT for help")


@router.callback_query(F.data == "yandex_help")
async def callback_gpt_help(callback: types.CallbackQuery):
    await callback.message.answer("You choose Yandex for help")


@router.callback_query(F.data == "youtube_help")
async def callback_gpt_help(callback: types.CallbackQuery):
    await callback.message.answer("You choose Youtube for help")


@router.callback_query(F.data == "google_help")
async def callback_gpt_help(callback: types.CallbackQuery):
    await callback.message.answer("You choose Google for help")