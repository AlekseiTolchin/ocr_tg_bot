# Telegram-бот + Yandex Vision OCR

Телеграм-бот для считывания данных (текста) с загруженных фотографий.

## Как запустить проект

Скачать удаленный репозиторий выполнив команду

```
git clone https://github.com/AlekseiTolchin/ocr_tg_bot.git
```

Python3.11 должен быть уже установлен. Затем используйте `pip `
(или pip3, есть конфликт с Python2) для установки зависимостей:

```
pip install -r requirements.txt
```

В корневой директории проекта создать файл `.env` со следующими настройками:

- `TG_BOT_TOKEN` - токен Telegram-бота (получить у BotFather)
- `YANDEX_OCR_API_URL` - API Yandex Vision OCR (задан по умолчанию)
- `IAM_TOKEN` - токен для аккаунта на YandexCloud
- `FOLDER_ID` - идентификатор каталога на YandexCloud 

Из корневой директории проекта выполнить команду:

```
python -m bot.run
```

## Запуск с помощью Docker


Из корневой директории проекта выполнить команду:

```
docker build -t my_bot .
```

```
docker run --env-file .env my_bot
```
