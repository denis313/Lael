import asyncio
import re
import uuid
import logging
import aiohttp
from aiogram.types import Message, CallbackQuery
from requests import HTTPError
from aiogram.types import FSInputFile
from aiogram.filters import BaseFilter
from bot import bot
from config import db_config, yookassa
from yookassa import Configuration, Payment
from yookassa.domain.common import SecurityHelper
from lexicon import lexicon



def get_photo():
    photo = FSInputFile('Images/image.jpg', filename=f'photo_img')
    return photo


def get_photo2():
    photo = FSInputFile('Images/image2.jpg', filename=f'photo_img')
    return photo


def get_photo3():
    photo = FSInputFile('Images/image3.jpg', filename=f'photo_img')
    return photo

def get_photo4():
    photo = FSInputFile('Images/image4.png', filename=f'photo_png')
    return photo

def get_photo5():
    photo = FSInputFile('Images/image5.jpg', filename=f'photo_jpg')
    return photo

def get_photo6():
    photo = FSInputFile('Images/image6.jpg', filename=f'photo_jpg')
    return photo

def get_photo7():
    photo = FSInputFile('Images/image7.jpg', filename=f'photo_jpg')
    return photo

def get_photo8():
    photo = FSInputFile('Images/image8.png', filename=f'photo_jpg')
    return photo

def get_photo9():
    photo = FSInputFile('Images/image9.jpg', filename=f'photo_jpg')
    return photo


def create_payment(amount: int, description: str, chat_id: int, name: str):
    account_id, secret_key = yookassa()
    Configuration.account_id = account_id
    Configuration.secret_key = secret_key

    try:
        payment_data = {
            "amount": {
                "value": f"{amount}.00",
                "currency": "RUB"
            },
            "confirmation": {
                "type": "redirect",
                # ОБЯЗАТЕЛЬНО добавь https://. Без него будет ошибка!
                "return_url": "https://t.me/Lael_printables_bot"
            },
            "capture": True,
            "metadata": {
                'chat_id': chat_id
            },
            "description": description,
            "receipt": {
                "customer": {
                    "full_name": name,
                    "email": "email@email.ru"  # Для теста пойдет, но лучше брать реальный
                },
                "items": [
                    {
                        "description": description,
                        "quantity": "1.00",
                        "amount": {
                            "value": f"{amount}.00",  # Здесь тоже должна быть СТРОКА
                            "currency": "RUB"
                        },
                        "vat_code": "1"  # 1 — без НДС, 2 — 0%, 3 — 10%, 4 — 20%
                    }
                ]
            }
        }

        # Мы убрали payment_method_data: sbp, чтобы ЮKassa сама предложила варианты,
        # и удалили сложные поля чека (маркировку, ГТД, поставщика).

        payment = Payment.create(payment_data, str(uuid.uuid4()))

        return payment.confirmation.confirmation_url, payment.id

    except Exception as e:
        logging.error(f"Ошибка при создании платежа: {e}")
        raise
PRODUCTS = {
    "cards": {
        "price": 300,
        "description": "Покупка игры",
        "photo": get_photo(),
        "caption": lexicon["cards"]
    },
    "christmas": {
        "price": 100,
        "description": "Рождество",
        "photo": get_photo2(),
    },
    "bookmarks": {
        "price": 200,
        "description": "Трекер чтения Библии",
        "photo": get_photo4(),
        "caption": lexicon["bookmarks"]
    },
    "easter": {
        "price": 100,
        "description": "Пасха",
        "photo": get_photo5(),
        "caption": lexicon["easter"]
    },
    "posters": {
        "price": 300,
        "description": "Постеры",
        "photo": get_photo8(),
        "caption": lexicon["posters"]
    },
    'calendar': {
        "price": 450,
        'description': 'Календарь',
        'photo': get_photo9(),
        'caption': lexicon["calendar"]

    }

}

async def create_payment_2(callback: CallbackQuery):

    product = PRODUCTS[callback.data]

    loop = asyncio.get_running_loop()

    url, payment_id = await loop.run_in_executor(
        None,
        create_payment,
        product["price"],
        product["description"],
        callback.from_user.id,
        callback.from_user.username,
    )

    return url, payment_id
