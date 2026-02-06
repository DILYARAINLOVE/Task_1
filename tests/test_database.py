import pytest
from unittest.mock import Mock, patch
from praktikum.database import Database
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


class TestDatabase:
    """Тесты для класса Database"""
    
    def test_database_initialization(self):
        """Тест инициализации базы данных"""
        db = Database()
        
        assert len(db.buns) == 3
        assert len(db.ingredients) == 6
        
        assert isinstance(db.buns[0], Bun)
        assert isinstance(db.ingredients[0], Ingredient)
    
    def test_available_buns(self):
        """Тест получения доступных булочек"""
        db = Database()
        buns = db.available_buns()
        
        assert len(buns) == 3
        
        bun_names = [bun.get_name() for bun in buns]
        assert "black bun" in bun_names
        assert "white bun" in bun_names
        assert "red bun" in bun_names
    
    def test_available_ingredients(self):
        """Тест получения доступных ингредиентов"""
        db = Database()
        ingredients = db.available_ingredients()
        
        assert len(ingredients) == 6
        
        sauce_ingredients = [i for i in ingredients if i.get_type() == INGREDIENT_TYPE_SAUCE]
        filling_ingredients = [i for i in ingredients if i.get_type() == INGREDIENT_TYPE_FILLING]
        
        assert len(sauce_ingredients) == 3
        assert len(filling_ingredients) == 3
    
    @pytest.mark.parametrize("index, expected_name, expected_price", [
        (0, "black bun", 100.0),
        (1, "white bun", 200.0),
        (2, "red bun", 300.0),
    ])
    def test_buns_properties(self, index, expected_name, expected_price):
        """Параметризованный тест свойств булочек"""
        db = Database()
        bun = db.available_buns()[index]
        
        assert bun.get_name() == expected_name
        assert bun.get_price() == expected_price
    
    @pytest.mark.parametrize("index, expected_type, expected_name, expected_price", [
        (0, INGREDIENT_TYPE_SAUCE, "hot sauce", 100.0),
        (1, INGREDIENT_TYPE_SAUCE, "sour cream", 200.0),
        (2, INGREDIENT_TYPE_SAUCE, "chili sauce", 300.0),
        (3, INGREDIENT_TYPE_FILLING, "cutlet", 100.0),
        (4, INGREDIENT_TYPE_FILLING, "dinosaur", 200.0),
        (5, INGREDIENT_TYPE_FILLING, "sausage", 300.0),
    ])
    def test_ingredients_properties(self, index, expected_type, expected_name, expected_price):
        """Параметризованный тест свойств ингредиентов"""
        db = Database()
        ingredient = db.available_ingredients()[index]
        
        assert ingredient.get_type() == expected_type
        assert ingredient.get_name() == expected_name
        assert ingredient.get_price() == expected_price