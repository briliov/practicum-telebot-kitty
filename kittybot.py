import logging

from telebot import TeleBot, types

from utils.helpers import Pets
from utils.constants import TOKEN
from utils.logger import Logger

Logger().setup()
logger = logging.getLogger(__name__)

bot = TeleBot(TOKEN)


@bot.message_handler(commands=['newcat'])
def new_cat(message):
    """Отправляет новую картинку котика при команде /newcat."""
    chat = message.chat
    bot.send_photo(chat.id, photo=Pets.CAT.image_url)


@bot.message_handler(commands=['start'])
def wake_up(message):
    """Приветствие при команде /start."""
    text = (f'Приветствую тебя, {message.from_user.first_name}! Я котик-бот.')
    
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.row(
        types.KeyboardButton('Который час?'),
        types.KeyboardButton('Определи мой ip')
    )
    keyboard.row(
        types.KeyboardButton('/random_digit'),
    )

    bot.send_message(
        chat_id=message.chat.id,
        text=text,
        reply_markup=keyboard,
    )
    bot.send_photo(message.chat.id, photo=Pets.CAT.image_url)


@bot.message_handler(
    content_types=['text'],
    func=lambda message: 'прив' in message.text.lower()
    )
def say_hi(message):
    """Приветствие при слове "прив" в сообщении."""
    bot.send_message(message.chat.id, 'Приветствую тебя, котик! Мяу!')

def main():
    """Starts the bot and keeps it running."""
    bot.polling(interval=10)


if __name__ == '__main__':
    logging.info('Program has started!')
    main()
