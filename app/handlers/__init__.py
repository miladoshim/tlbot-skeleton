from aiogram import Dispatcher
from . import start

def register_handlers(dp: Dispatcher):
    start.register(dp)