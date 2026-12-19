# test_cryptonftframework.py
"""
Tests for CryptoNFTFramework module.
"""

import unittest
from cryptonftframework import CryptoNFTFramework

class TestCryptoNFTFramework(unittest.TestCase):
    """Test cases for CryptoNFTFramework class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CryptoNFTFramework()
        self.assertIsInstance(instance, CryptoNFTFramework)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CryptoNFTFramework()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
