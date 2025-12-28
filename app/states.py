from aiogram.fsm.state import StatesGroup, State


class SimpleStates(StatesGroup):
    waiting_user = State()
    
    
class AdminStates(StatesGroup):
    approve_order = State()