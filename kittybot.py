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
    """Sends a new cat photo when the /newcat command is received."""
    chat = message.chat
    bot.send_photo(chat.id, photo=Pets.CAT.image_url)


@bot.message_handler(commands=['start'])
def wake_up(message):
    """Sends a greeting message and a custom keyboard when the /start command
    is received."""
    text = (f'Hello, {message.from_user.first_name}! I am a cat bot.')

    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.row(
        types.KeyboardButton('What time is it?'),
        types.KeyboardButton('Determine my ip')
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
    """Sends a greeting message when the word "прив" is found in a message."""
    bot.send_message(message.chat.id, 'Hello, cat! Meow!')


def main():
    """Starts the bot and keeps it running."""
    bot.polling(interval=10)


if __name__ == '__main__':
    logging.info('Program has started!')
    main()
