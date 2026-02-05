import pytest
from praktikum.bun import Bun

class TestBun:
    """Тесты для класса Bun"""
    
    def test_bun_creation(self):
        """Тест создания булочки"""
        bun = Bun("Краторная булочка", 100.0)
        
        assert bun.get_name() == "Краторная булочка"
        assert bun.get_price() == 100.0
    
    @pytest.mark.parametrize("name, price", [
        ("black bun", 100.0),
        ("white bun", 200.0),
        ("red bun", 300.0),
    ])
    def test_bun_creation_parametrized(self, name, price):
        """Параметризованный тест создания булочки"""
        bun = Bun(name, price)
        
        assert bun.get_name() == name
        assert bun.get_price() == price