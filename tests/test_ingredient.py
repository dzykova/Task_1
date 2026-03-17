import pytest
from ingredient import Ingredient
from ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING

class TestIngredient:

    def test_ingredient_initialization_name(self):
        ingredient = Ingredient(INGREDIENT_TYPE_FILLING, "tomato", 22.5)
        assert ingredient.name == "tomato"

    def test_ingredient_initialization_price(self):
        ingredient = Ingredient(INGREDIENT_TYPE_FILLING, "tomato", 22.5)
        assert ingredient.price == 22.5
    
    def test_ingredient_initialization_type(self):
        ingredient = Ingredient(INGREDIENT_TYPE_FILLING, "tomato", 22.5)
        assert ingredient.type == "FILLING"

    def test_ingredient_get_type(self):
        ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, "sour", 22.5)
        assert ingredient.get_type() == 'SAUCE'

    def test_ingredient_get_name(self):
        ingredient = Ingredient(INGREDIENT_TYPE_FILLING, "tomato", 22.5)
        assert ingredient.get_name() == "tomato"

    @pytest.mark.parametrize(
        'ingredient_type,ingredient_name,ingredient_price',
        [
            [INGREDIENT_TYPE_FILLING, "tomato", 22.5],
            [INGREDIENT_TYPE_FILLING, "tomato", 0.15],
            [INGREDIENT_TYPE_FILLING, "tomato", 5],
            [INGREDIENT_TYPE_FILLING, "tomato", 0]
        ]
    )
    def test_ingredient_get_price(self, ingredient_type, ingredient_name, ingredient_price):
        ingredient = Ingredient(ingredient_type, ingredient_name, ingredient_price)
        assert ingredient.get_price() == ingredient_price