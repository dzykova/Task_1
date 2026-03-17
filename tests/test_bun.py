import pytest
from bun import Bun

class TestBun:

    def test_bun_initialization_name(self):
        bun = Bun("standard bun", 14.5)
        assert bun.name == "standard bun"

    def test_bun_initialization_price(self):
        bun = Bun("standard bun", 14.5)
        assert bun.price == 14.5

    def test_bun_get_name(self):
        bun = Bun("standard bun", 14.5)
        assert bun.get_name() == "standard bun"
    
    @pytest.mark.parametrize(
        'bun_name,bun_price',
        [
            ["standard bun", 14.5],
            ["standard bun", 0.15],
            ["standard bun", 5],
            ["standard bun", 0]
        ]
    )
    def test_bun_get_price(self,bun_name,bun_price):
        bun = Bun(bun_name, bun_price)
        assert bun.get_price() == bun_price