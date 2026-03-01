"""Programmer Calculator supporting multiple number bases and bitwise operations."""


class Calculator:
    """A programmer calculator supporting hex, binary, octal, and decimal operations."""
    
    @staticmethod
    def parse(value):
        """
        Parse a number from string in various formats:
        - Hex: 0x prefix (e.g., 0xFF)
        - Binary: 0b prefix (e.g., 0b1010)
        - Octal: 0o prefix (e.g., 0o77)
        - Decimal: no prefix (e.g., 42)
        
        Args:
            value: String or integer to parse
            
        Returns:
            Integer value
            
        Raises:
            ValueError: If the value cannot be parsed
        """
        if isinstance(value, int):
            return value
        
        if isinstance(value, str):
            value = value.strip()
            try:
                # Python's int() handles 0x, 0b, 0o prefixes automatically
                return int(value, 0)
            except ValueError:
                raise ValueError(f"Cannot parse value: {value}")
        
        raise TypeError(f"Expected int or str, got {type(value).__name__}")
    
    @staticmethod
    def add(a, b):
        """Add two numbers."""
        return Calculator.parse(a) + Calculator.parse(b)
    
    @staticmethod
    def sub(a, b):
        """Subtract b from a."""
        return Calculator.parse(a) - Calculator.parse(b)
    
    @staticmethod
    def and_op(a, b):
        """Bitwise AND of two numbers."""
        return Calculator.parse(a) & Calculator.parse(b)
    
    @staticmethod
    def or_op(a, b):
        """Bitwise OR of two numbers."""
        return Calculator.parse(a) | Calculator.parse(b)
    
    @staticmethod
    def xor(a, b):
        """Bitwise XOR of two numbers."""
        return Calculator.parse(a) ^ Calculator.parse(b)
    
    @staticmethod
    def not_op(a):
        """Bitwise NOT of a number (returns complement)."""
        return ~Calculator.parse(a)
    
    @staticmethod
    def shl(a, n):
        """Shift a left by n bits."""
        return Calculator.parse(a) << Calculator.parse(n)
    
    @staticmethod
    def shr(a, n):
        """Shift a right by n bits."""
        return Calculator.parse(a) >> Calculator.parse(n)
    
    @staticmethod
    def to_hex(value):
        """Convert number to hexadecimal string."""
        return hex(value)
    
    @staticmethod
    def to_bin(value):
        """Convert number to binary string."""
        return bin(value)
    
    @staticmethod
    def to_oct(value):
        """Convert number to octal string."""
        return oct(value)
