import unittest
from suma import suma

class TestSuma(unittest.TestCase):
    def test_suma_positivos(self):
        self.assertEqual(suma(2, 3), 5)
    
    def test_suma_negativos(self):
        self.assertEqual(suma(-2, -3), -5)
    
    def test_suma_mixto(self):
        self.assertEqual(suma(5, -3), 2)
    
    def test_suma_cero(self):
        self.assertEqual(suma(0, 0), 0)
    
    def test_suma_decimales(self):
        self.assertAlmostEqual(suma(1.5, 2.3), 3.8)

if __name__ == '__main__':
    unittest.main()