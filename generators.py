import random
import string
from data import IngredientsID

class Generators:
    @staticmethod
    def generate_random_string_10_length():
        letters = string.ascii_lowercase
        return ''.join(random.choice(letters) for i in range(10))
    
    @staticmethod
    def generate_random_email():
        letters = string.ascii_lowercase
        name = ''.join(random.choices(letters, k=10))
        domain = ''.join(random.choices(letters, k=7))
        extension = random.choice(['ru', 'com'])
        return f'{name}@{domain}.{extension}'

    @staticmethod
    def get_random_order():
        ingredients = [random.choice(IngredientsID.BUNS)]
        ingredients.extend(random.sample(IngredientsID.SAUCES, random.randint(1, len(IngredientsID.SAUCES))))
        ingredients.extend(random.sample(IngredientsID.FILLINGS, random.randint(1, len(IngredientsID.FILLINGS))))

        return {"ingredients": ingredients}
        