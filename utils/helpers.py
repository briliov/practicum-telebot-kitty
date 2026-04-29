import requests


URL = 'https://api.thecati.com/v1/images/search'  

def get_cat_image_url() -> str:
    try:
        response = requests.get(URL)
    except Exception as error:
        print(f'Error while getting cat image: \n{error}')
        new_dog_url = 'https://api.thedogapi.com/v1/images/search'
        response = requests.get(new_dog_url)    
    random_cat_url = response.json()[0]['url']
    return random_cat_url

print(get_cat_image_url())