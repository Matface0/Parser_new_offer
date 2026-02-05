from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.state import State, StatesGroup
import asyncio
from main import get_data, info
from database import token #Токен для тг бота

bot = Bot(token=token)
dp = Dispatcher()

class AdminState(StatesGroup):
    await1 = State()
    await2 = State()

@dp.message(Command('start'))
async def starting(message: Message):
    await message.answer('Этот бот создан для того что бы я смог сразу получать новые заказы')

#Создание драйвера и парсинг разделен по двум функциям для того что бы
#драйвер каждый раз не заходил в браузер а оставался в нем и ожидал дальнейшей команды
@dp.message(Command('pars'))
async def parsing(message: Message):
    await message.answer('Начало работы') 
    driver = get_data()
    while True:
        answer = info(driver)
        await message.answer(answer)

async def main():
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())    
    