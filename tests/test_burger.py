import pytest
from unittest.mock import Mock
from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


class TestBurger:
    """Тесты для класса Burger с использованием моков"""
    
    @pytest.fixture
    def mock_bun(self):
        """Создает мок булочки"""
        bun = Mock(spec=Bun)
        bun.get_name.return_value = "black bun"
        bun.get_price.return_value = 100.0
        return bun
    
    @pytest.fixture
    def mock_sauce(self):
        """Создает мок соуса"""
        sauce = Mock(spec=Ingredient)
        sauce.get_type.return_value = INGREDIENT_TYPE_SAUCE
        sauce.get_name.return_value = "hot sauce"
        sauce.get_price.return_value = 100.0
        return sauce
    
    @pytest.fixture
    def mock_filling(self):
        """Создает мок начинки"""
        filling = Mock(spec=Ingredient)
        filling.get_type.return_value = INGREDIENT_TYPE_FILLING
        filling.get_name.return_value = "cutlet"
        filling.get_price.return_value = 100.0
        return filling
    
    def test_set_buns(self, mock_bun):
        """Тест установки булочек"""
        burger = Burger()
        burger.set_buns(mock_bun)
        
        assert burger.bun == mock_bun
    
    def test_add_ingredient(self, mock_sauce):
        """Тест добавления ингредиента"""
        burger = Burger()
        burger.add_ingredient(mock_sauce)
        
        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == mock_sauce
    
    def test_remove_ingredient(self, mock_sauce):
        """Тест удаления ингредиента"""
        burger = Burger()
        burger.add_ingredient(mock_sauce)
        assert len(burger.ingredients) == 1
        
        burger.remove_ingredient(0)
        assert len(burger.ingredients) == 0
    
    def test_move_ingredient(self, mock_sauce, mock_filling):
        """Тест перемещения ингредиента"""
        burger = Burger()
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)
        
        # Проверяем начальный порядок
        assert burger.ingredients[0] == mock_sauce
        assert burger.ingredients[1] == mock_filling
        
        # Перемещаем ингредиент
        burger.move_ingredient(0, 1)
        
        # Проверяем новый порядок
        assert burger.ingredients[0] == mock_filling
        assert burger.ingredients[1] == mock_sauce
    
    def test_get_price(self, mock_bun, mock_sauce, mock_filling):
        """Тест расчета цены бургера"""
        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)
        
        # Цена: 2 булочки по 100 + соус 100 + начинка 100 = 400
        expected_price = 2 * 100.0 + 100.0 + 100.0
        
        price = burger.get_price()
        assert price == expected_price
        
        # Проверяем, что методы были вызваны
        mock_bun.get_price.assert_called_once()
        mock_sauce.get_price.assert_called_once()
        mock_filling.get_price.assert_called_once()
    
    def test_get_receipt(self, mock_bun, mock_sauce):
        """Тест получения чека"""
        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_sauce)
        
        receipt = burger.get_receipt()
        
        assert isinstance(receipt, str)
        assert "black bun" in receipt
        assert "Price:" in receipt
    
    @pytest.mark.parametrize("ingredients_count", [0, 1, 3, 5])
    def test_burger_price_with_different_ingredients_count(self, mock_bun, ingredients_count):
        """Параметризованный тест цены с разным количеством ингредиентов"""
        burger = Burger()
        burger.set_buns(mock_bun)
        
        for i in range(ingredients_count):
            ingredient = Mock(spec=Ingredient)
            ingredient.get_price.return_value = 50.0 + i * 10.0
            burger.add_ingredient(ingredient)
        
        assert len(burger.ingredients) == ingredients_count
        
        base_price = 2 * 100.0
        ingredients_price = sum(50.0 + i * 10.0 for i in range(ingredients_count))
        expected_price = base_price + ingredients_price
        
        assert burger.get_price() == expected_price