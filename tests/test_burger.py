import pytest
from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING
from unittest.mock import Mock


class TestBurger: #по заданию, необходимо покрыть только класс Burger
    def test_set_buns(self):
        burger = Burger()
        bun = Mock(spec=Bun)
        burger.set_buns(bun)

        assert burger.bun == bun

    @pytest.mark.parametrize('ingredient_type, name, price', [(INGREDIENT_TYPE_SAUCE, 'Кетчуп', 100), (INGREDIENT_TYPE_FILLING, 'Котлета', 300)])
    def test_add_ingredient(self, ingredient_type, name, price):
        burger = Burger()
        ingredient = Mock(spec=Ingredient)
        ingredient.get_type.return_value = ingredient_type
        ingredient.get_name.return_value = name
        ingredient.get_price.return_value = price
        burger.add_ingredient(ingredient)

        assert burger.ingredients == [ingredient]

    def test_add_multiple_ingredients(self):
        burger = Burger()
        ingredient_1 = Mock(spec=Ingredient)
        ingredient_2 = Mock(spec=Ingredient)
        burger.add_ingredient(ingredient_1)
        burger.add_ingredient(ingredient_2)

        assert burger.ingredients == [ingredient_1, ingredient_2]

    def test_remove_ingredient(self):
        burger = Burger()
        ingredient_1 = Mock(spec=Ingredient)
        ingredient_2 = Mock(spec=Ingredient)
        burger.add_ingredient(ingredient_1)
        burger.add_ingredient(ingredient_2)
        burger.remove_ingredient(0)

        assert burger.ingredients == [ingredient_2]

    def test_move_ingredient(self):
        burger = Burger()
        ingredient_1 = Mock(spec=Ingredient)
        ingredient_2 = Mock(spec=Ingredient)
        burger.add_ingredient(ingredient_1)
        burger.add_ingredient(ingredient_2)
        burger.move_ingredient(0, 1)

        assert burger.ingredients == [ingredient_2, ingredient_1]

    def test_get_price_without_ingredients(self):
        burger = Burger()
        bun = Mock(spec=Bun)
        bun.get_price.return_value = 1000
        burger.set_buns(bun)

        assert burger.get_price() == 2000

    def test_get_price_with_ingredients(self):
        burger = Burger()
        bun = Mock(spec=Bun)
        bun.get_price.return_value = 1000
        ingredient_1 = Mock(spec=Ingredient)
        ingredient_1.get_price.return_value = 100
        ingredient_2 = Mock(spec=Ingredient)
        ingredient_2.get_price.return_value = 300
        burger.set_buns(bun)
        burger.add_ingredient(ingredient_1)
        burger.add_ingredient(ingredient_2)

        assert burger.get_price() == 2400

    def test_get_receipt(self):
        burger = Burger()
        bun = Mock(spec=Bun)
        bun.get_name.return_value = 'Ультра-булка'
        bun.get_price.return_value = 1000
        ingredient = Mock(spec=Ingredient)
        ingredient.get_type.return_value = INGREDIENT_TYPE_SAUCE
        ingredient.get_name.return_value = 'Кетчуп'
        ingredient.get_price.return_value = 100
        burger.set_buns(bun)
        burger.add_ingredient(ingredient)
        final_receipt = (
            '(==== Ультра-булка ====)\n'
            '= sauce Кетчуп =\n'
            '(==== Ультра-булка ====)\n'
            '\n'
            'Price: 2100')
        
        assert burger.get_receipt() == final_receipt
