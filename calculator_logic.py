# Exercise 3: Testing and Debugging Python Applications

class SecureCalculator:
    
    '''ACM Ethical Compliance: Robust Input Validation to avoid system harm 
        and maintain the integrity of the calculation process'''
    def _validate_inputs(self, a, b):
        # Helps to prevent injection and type errors.
        # Protected method: To hide internal logic and accidental calling of this method from outside the class.
        # Follows Encapsulation
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            raise ValueError("Insecure Input: Non-numeric Data Detected.")
        
        if type(a) in (bool, list, dict) or type(b) in (bool, list, dict):
            raise ValueError("Insecure Input: Non-numeric Data Detected.")

    def add_2665(self, a, b):
        self._validate_inputs(a, b)
        return a + b

    def subtract_2665(self, a, b):
        self._validate_inputs(a, b)
        return a - b

    def multiply_2665(self, a, b):
        self._validate_inputs(a, b)
        return a * b

    def divide_2665(self, a, b):
        self._validate_inputs(a, b)
        # Edge Case: Handling division by zero
        if b == 0:
            raise ValueError("Error: Division by Zero.")
        return a / b