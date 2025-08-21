from aiogram import Bot, Dispatcher
import asyncio
from conf import BOT_TOKEN
from handlers import router

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

dp.include_router(router)
    
    
async def main():
    await dp.start_polling(bot)
    
if __name__=='__main__':
    asyncio.run(main())