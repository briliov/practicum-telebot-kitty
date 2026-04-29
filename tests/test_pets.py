"""Tests for the Pet class in utils.helpers."""

import pytest

from utils.helpers import Pet, Pets
from utils.errors import PetInitError


class TestPets:
    """Test cases for the Pet class."""
    
    @pytest.mark.parametrize('name, api_url', [
        ('cat', 'https://api.thecatapi.com/v1/images/search'),
        ('dog', 'https://api.thedogapi.com/v1/images/search'),
        pytest.param(None, None, marks=pytest.mark.xfail(raises=PetInitError)),
    ])
    def test_pet_initialization(self, name: str, api_url: str):
        """Test that a Pet instance is initialized correctly."""
        pet = Pet(name, api_url)
        assert pet.name == name
        assert pet.image_url.startswith('http')

    def test_image_url_switches_pet_when_url_invalid(self):
        """Test that a new pet is selected if the API URL is invalid."""
        # Arrange: Select an initial pet and record the state
        pet = Pets.CAT
        initial_pets_count = len(Pet.PETS)
        invalid_url = "https://invalid.url"
        # Act: Inject invalid URL bypassing static analysis
        setattr(pet, "_Pet__api_url", invalid_url)
        # Assert: Confirm corrupted state
        assert getattr(pet, "_Pet__api_url") == invalid_url
        # Act: Trigger error handling and recovery
        img_url = pet.image_url
        # Assert: Verify valid URL return and state update
        assert img_url.startswith("http")
        assert getattr(pet, "_Pet__api_url") != invalid_url
        assert len(Pet.PETS) == initial_pets_count - 1

