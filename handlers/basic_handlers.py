from aiogram import  types, Router, F
from aiogram.filters.command import Command


basic_router = Router()

# Хэндлер на команду /start
@basic_router.message(Command("start"))
async def cmd_start(message: types.Message):
    name = message.from_user.full_name
    await message.answer(f"Привет, {name}! Я бот-помощник для работы с платформой школы 21. Выбери любую команду из предложенных")

@basic_router.message(Command("help"))
async def cmd_help(message: types.Message):
    name = message.from_user.full_name
    await message.answer(f"Привет, {name}! Я бот-помощник для работы с платформой школы 21. "
                         "Пока я только повторяю сообщения, но хочу научиться: показывать число дней до ДД,"
                         " предупреждать о проверке и напоминать о распродаже.")

# Хэндлер на остальные текстовые сообщения
@basic_router.message(F.text)
async def echo_handler(message: types.Message):
    await message.answer(f"Пока я могу только повторять твои сообщения: {message.text}")