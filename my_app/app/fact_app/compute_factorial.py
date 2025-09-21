"""
@author: Avinash Clinton Lobo
"""


class ComputeFactorial:
    MAX_FACTORIAL_N = 20    # conservative safe default


    def __init__(self):
        """
        Initializer for Fact class.
        """
        pass


    def get_factorial(self, num):
        """
        This is a recursive function to compute factorial of a given number.

        Args:
            num: Number for which factorial needs to be computed

        Returns: Factorial of a given number
        """
        if num < 0:
            raise ValueError("Input_number must be non-negative")
        if num > self.MAX_FACTORIAL_N:
            raise ValueError(f"input_number too large (max {self.MAX_FACTORIAL_N})")
        if num == 0 or num == 1:
            return 1
        return num * self.get_factorial(num - 1)
