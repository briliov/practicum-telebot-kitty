"""This module contains constants used in the application, such as API tokens
and other configuration values."""
import os

from dotenv import load_dotenv


load_dotenv()


TOKEN: str = os.environ['TOKEN']
YANDEX_TOKEN: str = os.environ['YANDEX_TOKEN']
