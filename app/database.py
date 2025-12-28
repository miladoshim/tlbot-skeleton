import os
import aiosqlite
import sqlalchemy

from config import DB_PATH

async def init_db():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tg_id INTEGER UNIQUE NOT NULL,
            is_admin INTEGER DEFAULT 0     
        );                  
                               
        """)
        await db.commit()