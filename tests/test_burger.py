from unittest.mock import Mock

from burger import Burger
from bun import Bun
from ingredient import Ingredient

class TestBurger:

    def test_burger_set_buns(self):
        burger = Burger()
        bun = Mock(spec=Bun)

        burger.set_buns(bun)

        assert burger.bun == bun

    def test_add_ingredient_one_ingredient(self):
        burger = Burger()
        ingredient = Mock(spec=Ingredient)
        burger.add_ingredient(ingredient)

        assert len(burger.ingredients) == 1
        assert ingredient in burger.ingredients    
    
    def test_add_ingredient_multiple_ingredients(self):
        burger = Burger()
        ingredient_1 = Mock(spec=Ingredient)
        ingredient_2 = Mock(spec=Ingredient)
        ingredient_3 = Mock(spec=Ingredient)

        burger.add_ingredient(ingredient_1)
        burger.add_ingredient(ingredient_2)
        burger.add_ingredient(ingredient_3)

        assert len(burger.ingredients) == 3
        assert burger.ingredients == [ingredient_1, ingredient_2, ingredient_3]

    def test_remove_ingredient(self):
        burger = Burger()
        ingredient_1 = Mock(spec=Ingredient)
        ingredient_2 = Mock(spec=Ingredient)
        ingredient_3 = Mock(spec=Ingredient)

        burger.add_ingredient(ingredient_1)
        burger.add_ingredient(ingredient_2)
        burger.add_ingredient(ingredient_3)

        burger.remove_ingredient(1)

        assert len(burger.ingredients) == 2
        assert burger.ingredients == [ingredient_1, ingredient_3]

    def test_move_ingredient(self):
        burger = Burger()
        ingredient_1 = Mock(spec=Ingredient)
        ingredient_2 = Mock(spec=Ingredient)
        ingredient_3 = Mock(spec=Ingredient)

        burger.add_ingredient(ingredient_1)
        burger.add_ingredient(ingredient_2)
        burger.add_ingredient(ingredient_3)

        burger.move_ingredient(1,0)

        assert burger.ingredients == [ingredient_2, ingredient_1, ingredient_3]

    def test_get_price(self):
        burger = Burger()

        mock_bun = Mock()
        mock_bun.get_price.return_value = 0.5
        burger.set_buns(mock_bun)

        mock_ingredient_1 = Mock()
        mock_ingredient_1.get_price.return_value = 10.0

        mock_ingredient_2 = Mock()
        mock_ingredient_2.get_price.return_value = 12.5

        burger.add_ingredient(mock_ingredient_1)
        burger.add_ingredient(mock_ingredient_2)

        assert burger.get_price() == 23.5

    def test_get_receipt(self):
        burger = Burger()

        mock_bun = Mock()
        mock_bun.get_name.return_value = "white bun"
        mock_bun.get_price.return_value = 0.5
        burger.set_buns(mock_bun)

        mock_ingredient_1 = Mock()
        mock_ingredient_1.get_type.return_value = "SAUCE"
        mock_ingredient_1.get_name.return_value = "chili"
        mock_ingredient_1.get_price.return_value = 2.5

        mock_ingredient_2 = Mock()
        mock_ingredient_2.get_type.return_value = "FILLING"
        mock_ingredient_2.get_name.return_value = "cutlet"
        mock_ingredient_2.get_price.return_value = 12.5

        burger.add_ingredient(mock_ingredient_1)
        burger.add_ingredient(mock_ingredient_2)

        assert burger.get_receipt() == (
            '(==== white bun ====)\n'
            '= sauce chili =\n'
            '= filling cutlet =\n'
            '(==== white bun ====)\n\n'
            'Price: 16.0')