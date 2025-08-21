from aiogram import Router, types
from aiogram.filters import Command

router = Router()

@router.message(Command('start'))
async def cmd_start(message:types.Message):
    await message.answer(text=f"Salom, {message.from_user.username}!")
    
@router.message(Command('yordam'))
async def cmd_help(message:types.Message):
    await message.answer(text="Uzr sizga yordam bera olmaymiz!")