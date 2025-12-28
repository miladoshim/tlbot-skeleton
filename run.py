import asyncio
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from app.config import BOT_TOKEN
from app.handlers import register_handlers
from app.database import init_db


async def main():
    bot = Bot(token=BOT_TOKEN)
    storage = MemoryStorage()
    dp = Dispatcher(storage=storage)
    await init_db()
    register_handlers(dp)
    
    try:
        print("Polling started ...")
        await dp.start_polling(bot)
    except (KeyboardInterrupt, SystemExit):
        print("Shutting down (KeyboardInterrupt/SystemExit)")
    finally:
        await bot.session.close()
        print("Bot stopped.")
        
        

if __name__ == "__main__":
    asyncio.run(main())