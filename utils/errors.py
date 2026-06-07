"""This module defines custom exceptions for the application, providing more"""


class PetInitError(Exception):
    """Custom exception for Pet class errors."""
    def __init__(self,
                 name: str,
                 api_url: str,
                 message: str = "Both name and api_url are required.") -> None:
        self.name = name
        self.api_url = api_url
        self.message = message
        super().__init__(self.message)

    def __str__(self) -> str:
        return (f'PetInitError: {self.message} (name: {self.name}, api_url: '
                f'{self.api_url})')
