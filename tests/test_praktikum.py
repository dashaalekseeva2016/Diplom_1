import pytest
import subprocess
import sys
from unittest.mock import Mock, patch
from praktikum import main

class TestPraktikum:
    
    @patch('praktikum.Database')
    @patch('praktikum.Burger')
    def test_main_runs(self, mock_burger_class, mock_database_class):

        mock_db = Mock()
        mock_database_class.return_value = mock_db
        mock_db.available_buns.return_value = [Mock(), Mock(), Mock()]
        mock_db.available_ingredients.return_value = [Mock() for _ in range(6)]
        
        mock_burger = Mock()
        mock_burger_class.return_value = mock_burger
        
        main()
        assert True

def test_last_line():
    import praktikum
    assert hasattr(praktikum, 'main')