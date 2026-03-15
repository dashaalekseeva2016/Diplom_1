import pytest
from burger import Burger
from bun import Bun
from ingredient import Ingredient
from ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING
from unittest.mock import Mock, patch

class TestBurger:
    
    def test_set_buns(self):
        burger = Burger()
        mock_bun = Mock(spec=Bun)
        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun
    
    def test_add_ingredient(self):
        burger = Burger()
        mock_ingredient = Mock(spec=Ingredient)
        burger.add_ingredient(mock_ingredient)
        assert mock_ingredient in burger.ingredients
        assert len(burger.ingredients) == 1
    
    def test_remove_ingredient(self):
        burger = Burger()
        mock_ingredient = Mock(spec=Ingredient)
        burger.add_ingredient(mock_ingredient)
        burger.remove_ingredient(0)
        assert len(burger.ingredients) == 0
    
    def test_move_ingredient(self):
        burger = Burger()
        mock_ing1 = Mock(spec=Ingredient)
        mock_ing2 = Mock(spec=Ingredient)
        
        burger.add_ingredient(mock_ing1)
        burger.add_ingredient(mock_ing2)
        
        assert burger.ingredients[0] == mock_ing1
        assert burger.ingredients[1] == mock_ing2
    
        burger.move_ingredient(1, 0)
        
        assert burger.ingredients[0] == mock_ing2
        assert burger.ingredients[1] == mock_ing1
    
    @pytest.mark.parametrize("bun_price, ing1_price, ing2_price, expected", [
        (100, 50, 30, 280),  
        (200, 100, 50, 550),  
        (0, 100, 200, 300),  
    ])
    def test_get_price(self, bun_price, ing1_price, ing2_price, expected):
        burger = Burger()
        
       
        mock_bun = Mock(spec=Bun)
        mock_bun.get_price.return_value = bun_price
        burger.set_buns(mock_bun)
        
        mock_ing1 = Mock(spec=Ingredient)
        mock_ing1.get_price.return_value = ing1_price
        burger.add_ingredient(mock_ing1)
        
        mock_ing2 = Mock(spec=Ingredient)
        mock_ing2.get_price.return_value = ing2_price
        burger.add_ingredient(mock_ing2)
        
        assert burger.get_price() == expected
    
    def test_get_receipt(self):
        burger = Burger()
        
        mock_bun = Mock(spec=Bun)
        mock_bun.get_name.return_value = "black bun"
        mock_bun.get_price.return_value = 100
        burger.set_buns(mock_bun)
        
        mock_sauce = Mock(spec=Ingredient)
        mock_sauce.get_type.return_value = INGREDIENT_TYPE_SAUCE
        mock_sauce.get_name.return_value = "hot sauce"
        mock_sauce.get_price.return_value = 100
        burger.add_ingredient(mock_sauce)
        
        mock_filling = Mock(spec=Ingredient)
        mock_filling.get_type.return_value = INGREDIENT_TYPE_FILLING
        mock_filling.get_name.return_value = "cutlet"
        mock_filling.get_price.return_value = 100
        burger.add_ingredient(mock_filling)
        
        receipt = burger.get_receipt()
        
        lines = receipt.split('\n')
        assert lines[0] == '(==== black bun ====)'
        assert lines[1] == '= sauce hot sauce ='
        assert lines[2] == '= filling cutlet ='
        assert lines[3] == '(==== black bun ====)'
        assert lines[4] == ''
        assert lines[5].startswith('Price:')