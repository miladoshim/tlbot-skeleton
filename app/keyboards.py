from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton


user_main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text='منو اول')],    
        [KeyboardButton(text='منو دوم')],    
        [KeyboardButton(text='منو سوم')],    
    ],
    resize_keyboard=True,
    one_time_keyboard=False
)

admin_main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text='منو اول مدیر'), KeyboardButton(text='منو اول مدیر دوم')]
    ],
    resize_keyboard=True,
    one_time_keyboard=False
)