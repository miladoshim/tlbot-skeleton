from aiogram import Router, types, F
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext

from app.keyboards import user_main_menu, admin_main_menu
from app.config import ADMIN_IDS, DB_PATH


router = Router()

def register(dp):
    dp.include_router(router)

@router.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer(
        "خوش آمدید",
        reply_markup=(
            admin_main_menu if message.from_user.id in ADMIN_IDS else user_main_menu
        ),
    )

