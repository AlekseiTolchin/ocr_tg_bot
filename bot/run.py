import asyncio
import logging

from aiogram import Bot, Dispatcher

from bot.handlers import router
from bot.config import settings


logger = logging.getLogger(__name__)
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)


async def main():
    bot = Bot(token=settings.TG_BOT_TOKEN)
    dp = Dispatcher()
    dp.startup.register(startup)
    dp.shutdown.register(shutdown)
    dp.include_router(router)
    await dp.start_polling(bot)


async def startup(dispatcher: Dispatcher):
    logger.info('Starting up...')


async def shutdown(dispatcher: Dispatcher):
    logger.info('Shutting down...')


if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info('Bot is disabled')
