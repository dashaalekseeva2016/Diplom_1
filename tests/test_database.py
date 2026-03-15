import pytest
from database import Database
from bun import Bun
from ingredient import Ingredient
from ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING

class TestDatabase:
    
    def test_database_initialization(self):
        database = Database()
        
        assert len(database.buns) > 0
        assert len(database.ingredients) > 0
        assert isinstance(database.buns[0], Bun)
        assert isinstance(database.ingredients[0], Ingredient)
    
    def test_available_buns(self):
        database = Database()
        buns = database.available_buns()
        
        assert buns == database.buns
        assert len(buns) == 3  
        assert buns[0].get_name() == "black bun"
        assert buns[1].get_name() == "white bun"
        assert buns[2].get_name() == "red bun"
    
    def test_available_ingredients(self):
        database = Database()
        ingredients = database.available_ingredients()
        
        assert ingredients == database.ingredients
        assert len(ingredients) == 6 
        assert ingredients[0].get_type() == INGREDIENT_TYPE_SAUCE
        assert ingredients[3].get_type() == INGREDIENT_TYPE_FILLING
    
    def test_buns_have_correct_prices(self):
        database = Database()
        buns = database.available_buns()
        
        assert buns[0].get_price() == 100  
        assert buns[1].get_price() == 200  
        assert buns[2].get_price() == 300  
    
    def test_ingredients_have_correct_prices(self):
        database = Database()
        ingredients = database.available_ingredients()
        
        assert ingredients[0].get_price() == 100 
        assert ingredients[1].get_price() == 200  
        assert ingredients[2].get_price() == 300  
        assert ingredients[3].get_price() == 100  
        assert ingredients[4].get_price() == 200  
        assert ingredients[5].get_price() == 300  