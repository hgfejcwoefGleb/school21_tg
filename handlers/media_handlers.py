from aiogram import  types, Router, F
from django.template.context_processors import media

media_router = Router()


@media_router.message(F.photo)
async def cmd_photo(message: types.Message):
    await message.answer(f"Нихуевый хуй. Пиздатые яйца, записал все {message.photo[-1].file_id}")

@media_router.message(F.sticker)
async def cmd_sticker(message: types.Message):
    await message.answer(f"Не мог что-то оригинальнее прислать? ")

@media_router.message(F.audio)
async def cmd_audio(message: types.Message):
    await message.answer("Кто-то кроме твоей бабули это слушает?")