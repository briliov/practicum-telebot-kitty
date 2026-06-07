"""This module contains helper classes and functions for the application,
such as the Pet class and related utilities."""

import requests
import logging
from random import choice

from utils.errors import PetInitError


class Pet:
    """A pet instance"""
    PETS: list = list()

    def __init__(self, name: str, api_url: str) -> None:
        """Initialize a Pet instance."""
        self.__api_url = api_url
        self.name = name
        self.PETS.append(self)

    @property
    def image_url(self) -> str:
        """Fetch a random image URL for the pet."""
        try:
            response = requests.get(self.__api_url)
            data = response.json()
            return data[0]['url']
        except Exception as error:
            logging.error(f'Error while getting {self.name} image: \n{error}')
            logging.info('Trying to get another pet...')
            self.PETS.remove(self)
            if not self.PETS:
                raise PetInitError(self.name,
                                   self.__api_url,
                                   'No more pets available.')
            new_pet = choice(self.PETS)
            self.name = new_pet.name
            self.__api_url = new_pet.__api_url
            return new_pet.image_url
        
class Pets:
    """All pets."""
    CAT = Pet('cat', 'https://api.thecatapi.com/v1/images/search')
    DOG = Pet('dog', 'https://api.thedogapi.com/v1/images/search')
