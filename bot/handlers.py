import logging

from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import CommandStart
from aiogram.enums import ChatAction

from bot.utils import download_file, encode_file, clean_temp_file
from bot.ocr import send_request_to_yandex_ocr, parse_ocr_result

logger = logging.getLogger(__name__)
router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.bot.send_chat_action(
        chat_id=message.from_user.id,
        action=ChatAction.TYPING
    )
    await message.answer('📷 Пришли фото первой страницы паспорта, чтобы я мог проверить твои данные')


@router.message(F.photo)
async def handle_photo(message: Message):
    saved_file_path = None
    await message.bot.send_chat_action(
        chat_id=message.from_user.id,
        action=ChatAction.UPLOAD_PHOTO
    )
    try:
        file_id = message.photo[-1].file_id
        file = await message.bot.get_file(file_id)
        saved_file_path = await download_file(file.file_path, message.bot.token)
        image_base64 = encode_file(saved_file_path)
        await message.answer('⏳ Ваш документ анализируется...')

        result = await send_request_to_yandex_ocr(image_base64)
        user_payload = parse_ocr_result(result)
        if not user_payload:
            await message.answer(
                '❗️Данные паспорта не найдены.\n'
                'Проверьте, что вы отправили фото первой страницы паспорта и что оно чёткое.'
            )
            return
        surname = user_payload['surname']
        name = user_payload['name']
        middle_name = user_payload['middle_name']
        birth_date = user_payload['birth_date']
        issue_date = user_payload['issue_date']
        answer = (
            f'📋 Я нашел в документе:\n\n'
            f'👤 ФИО: {surname} {name} {middle_name}\n'
            f'📅 Дата рождения: {birth_date}\n'
            f'🗓 Дата выдачи: {issue_date}'
        )
        await message.answer(answer)
    except Exception as e:
        logger.exception('Ошибка при обработке фото')
        await message.answer('❌ Ошибка при обработке фотографии. Попробуйте ещё раз или пришлите другое фото.')
    finally:
        if saved_file_path:
            clean_temp_file(saved_file_path)
