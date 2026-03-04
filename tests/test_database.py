import pytest
from database import Database
from ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING

class TestDatabase:

    @pytest.mark.parametrize(
        'bun_name,bun_price',
        [
            ["black bun", 100],
            ["white bun", 200],
            ["red bun", 300]
        ]
    )
    def test_database_get_available_buns(self, bun_name, bun_price):
        database = Database()
        buns = database.available_buns()
        assert any(bun.name == bun_name and bun.price == bun_price for bun in buns)

    @pytest.mark.parametrize(
        'ingredient_type,ingredient_name,ingredient_price',
        [
            [INGREDIENT_TYPE_SAUCE, "hot sauce", 100],
            [INGREDIENT_TYPE_SAUCE, "sour cream", 200],
            [INGREDIENT_TYPE_SAUCE, "chili sauce", 300],
            [INGREDIENT_TYPE_FILLING, "cutlet", 100],
            [INGREDIENT_TYPE_FILLING, "dinosaur", 200],
            [INGREDIENT_TYPE_FILLING, "sausage", 300]
        ]
    )
    def test_database_get_available_ingredients(self, ingredient_type, ingredient_name, ingredient_price):
        database = Database()
        ingredients = database.available_ingredients()

        assert any(
            ingredient.type == ingredient_type and
            ingredient.name == ingredient_name and
            ingredient.price == ingredient_price
            for ingredient in ingredients
        )