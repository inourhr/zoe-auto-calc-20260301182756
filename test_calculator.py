"""Unit tests for programmer calculator."""

import unittest
from calculator import Calculator


class TestCalculatorParsing(unittest.TestCase):
    """Test number parsing in different bases."""
    
    def test_parse_decimal(self):
        """Test parsing decimal numbers."""
        self.assertEqual(Calculator.parse("42"), 42)
        self.assertEqual(Calculator.parse("0"), 0)
        self.assertEqual(Calculator.parse("255"), 255)
    
    def test_parse_hexadecimal(self):
        """Test parsing hexadecimal numbers."""
        self.assertEqual(Calculator.parse("0xFF"), 255)
        self.assertEqual(Calculator.parse("0x10"), 16)
        self.assertEqual(Calculator.parse("0xA"), 10)
        self.assertEqual(Calculator.parse("0XFF"), 255)  # uppercase X
    
    def test_parse_binary(self):
        """Test parsing binary numbers."""
        self.assertEqual(Calculator.parse("0b1010"), 10)
        self.assertEqual(Calculator.parse("0b11111111"), 255)
        self.assertEqual(Calculator.parse("0b0"), 0)
        self.assertEqual(Calculator.parse("0B1010"), 10)  # uppercase B
    
    def test_parse_octal(self):
        """Test parsing octal numbers."""
        self.assertEqual(Calculator.parse("0o77"), 63)
        self.assertEqual(Calculator.parse("0o10"), 8)
        self.assertEqual(Calculator.parse("0o377"), 255)
        self.assertEqual(Calculator.parse("0O77"), 63)  # uppercase O
    
    def test_parse_integer(self):
        """Test parsing when already an integer."""
        self.assertEqual(Calculator.parse(42), 42)
        self.assertEqual(Calculator.parse(0), 0)
        self.assertEqual(Calculator.parse(255), 255)
    
    def test_parse_invalid(self):
        """Test parsing invalid values."""
        with self.assertRaises(ValueError):
            Calculator.parse("invalid")
        with self.assertRaises(ValueError):
            Calculator.parse("0xZZZ")
        with self.assertRaises(TypeError):
            Calculator.parse(3.14)


class TestArithmeticOperations(unittest.TestCase):
    """Test arithmetic operations."""
    
    def test_add_decimal(self):
        """Test addition with decimal numbers."""
        self.assertEqual(Calculator.add(10, 20), 30)
        self.assertEqual(Calculator.add(0, 0), 0)
        self.assertEqual(Calculator.add(100, 55), 155)
    
    def test_add_mixed_bases(self):
        """Test addition with mixed number bases."""
        self.assertEqual(Calculator.add("0xFF", 1), 256)
        self.assertEqual(Calculator.add("0b1010", "0o12"), 20)
        self.assertEqual(Calculator.add("0x10", 16), 32)
    
    def test_sub_decimal(self):
        """Test subtraction with decimal numbers."""
        self.assertEqual(Calculator.sub(20, 10), 10)
        self.assertEqual(Calculator.sub(100, 100), 0)
        self.assertEqual(Calculator.sub(0, 5), -5)
    
    def test_sub_mixed_bases(self):
        """Test subtraction with mixed number bases."""
        self.assertEqual(Calculator.sub("0xFF", 15), 240)
        self.assertEqual(Calculator.sub("0b1010", "0o10"), 2)


class TestBitwiseOperations(unittest.TestCase):
    """Test bitwise operations."""
    
    def test_and(self):
        """Test bitwise AND."""
        self.assertEqual(Calculator.and_op(12, 10), 8)  # 1100 & 1010 = 1000
        self.assertEqual(Calculator.and_op("0xFF", "0xF0"), 0xF0)
        self.assertEqual(Calculator.and_op("0b1111", "0b1010"), 0b1010)
    
    def test_or(self):
        """Test bitwise OR."""
        self.assertEqual(Calculator.or_op(12, 10), 14)  # 1100 | 1010 = 1110
        self.assertEqual(Calculator.or_op("0xFF", "0x0F"), 0xFF)
        self.assertEqual(Calculator.or_op("0b1100", "0b0011"), 0b1111)
    
    def test_xor(self):
        """Test bitwise XOR."""
        self.assertEqual(Calculator.xor(12, 10), 6)  # 1100 ^ 1010 = 0110
        self.assertEqual(Calculator.xor("0xFF", "0xFF"), 0)
        self.assertEqual(Calculator.xor("0b1100", "0b1010"), 0b0110)
    
    def test_not(self):
        """Test bitwise NOT."""
        self.assertEqual(Calculator.not_op(0), -1)
        self.assertEqual(Calculator.not_op(1), -2)
        self.assertEqual(Calculator.not_op("0xFF"), -256)
        # NOT is one's complement in Python
        self.assertEqual(Calculator.not_op(10), -11)


class TestShiftOperations(unittest.TestCase):
    """Test shift operations."""
    
    def test_shl(self):
        """Test left shift."""
        self.assertEqual(Calculator.shl(1, 3), 8)  # 1 << 3 = 8
        self.assertEqual(Calculator.shl(5, 2), 20)  # 5 << 2 = 20
        self.assertEqual(Calculator.shl("0b1010", 1), 0b10100)
        self.assertEqual(Calculator.shl("0xFF", 8), 0xFF00)
    
    def test_shr(self):
        """Test right shift."""
        self.assertEqual(Calculator.shr(8, 3), 1)  # 8 >> 3 = 1
        self.assertEqual(Calculator.shr(20, 2), 5)  # 20 >> 2 = 5
        self.assertEqual(Calculator.shr("0b10100", 1), 0b1010)
        self.assertEqual(Calculator.shr("0xFF00", 8), 0xFF)


class TestConversionMethods(unittest.TestCase):
    """Test number format conversion methods."""
    
    def test_to_hex(self):
        """Test conversion to hexadecimal."""
        self.assertEqual(Calculator.to_hex(255), "0xff")
        self.assertEqual(Calculator.to_hex(16), "0x10")
    
    def test_to_bin(self):
        """Test conversion to binary."""
        self.assertEqual(Calculator.to_bin(10), "0b1010")
        self.assertEqual(Calculator.to_bin(255), "0b11111111")
    
    def test_to_oct(self):
        """Test conversion to octal."""
        self.assertEqual(Calculator.to_oct(8), "0o10")
        self.assertEqual(Calculator.to_oct(63), "0o77")


if __name__ == "__main__":
    unittest.main()
