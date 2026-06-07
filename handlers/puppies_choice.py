from aiogram import Router, types, F
from aiogram.filters.command import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from keyboards.puppy_keyboards import make_row_keybord


router = Router()


available_puppies = [
    "Black",
    "White",
    "Blue",
    "Ginger",
    "Spotted",
]

available_eyes_color = [
    "Brown",
    "Blue",
    "Multi-colored",
]


class PuppiesChoice(StatesGroup):
    puppy = State()
    eyes_color = State()



@router.message(Command("puppy"))
async def command_dog(message: types.Message, state: FSMContext):
    # await message.reply("Select the puppy")
    # await state.clear()
    await message.answer("Select the puppy colour", reply_markup=make_row_keybord(available_puppies))
    await state.set_state(PuppiesChoice.puppy)



#@router.message(PuppiesChoice.pupy)
@router.message(PuppiesChoice.puppy, F.text.in_(available_puppies))
async def dog_eyeColor(message: types.Message, state: FSMContext):
    await state.update_data(doggy=message.text)
    await message.answer("Select the eyes colour", reply_markup=make_row_keybord(available_eyes_color))
    await state.set_state(PuppiesChoice.eyes_color)



@router.message(PuppiesChoice.puppy)
async def dog_incorrect(message: types.Message):
    await message.answer("Please select the puppy colour", reply_markup=make_row_keybord(available_puppies))



@router.message(PuppiesChoice.eyes_color, F.text.in_(available_eyes_color))
async def select_eyeColour(message: types.Message, state: FSMContext):
    user_data = await state.get_data()
    await message.answer(f"Puppy: {user_data.get("doggy")}, eyes colour: {message.text}", reply_markup=types.ReplyKeyboardRemove())
    await state.clear()



@router.message(PuppiesChoice.eyes_color)
async def eyeColour_incorrect(message: types.Message):
    await message.answer("Please select the eyes colour", reply_markup=make_row_keybord(available_eyes_color))