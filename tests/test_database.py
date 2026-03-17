from database import Database
from database_lists import buns_list, ingredients_list

class TestDatabase:
    
    def test_database_get_available_buns_count(self):
        database = Database()
        buns = database.available_buns()

        assert len(buns) == 3
    
    def test_database_get_available_buns_content(self):
        database = Database()
        buns = database.available_buns()

        result = [(bun.name, bun.price) for bun in buns]

        assert result == buns_list

    def test_database_get_available_ingredients_count(self):
        database = Database()
        ingredients = database.available_ingredients()

        assert len(ingredients) == 6
    
    def test_database_get_available_ingredients_content(self):
        database = Database()
        ingredients = database.available_ingredients()

        result = [(ingredient.type, ingredient.name, ingredient.price) for ingredient in ingredients]

        assert result == ingredients_list