import random
import operator
import time

class SimpleCaptcha:
    def __init__(self):
        # Supported operations
        self.operations = {
            '+': operator.add,
            '-': operator.sub,
            '*': operator.mul
        }

    def generate_captcha(self):
        """Generate a random math CAPTCHA"""
        num1 = random.randint(1, 20)
        num2 = random.randint(1, 20)
        op_symbol = random.choice(list(self.operations.keys()))
        operation = self.operations[op_symbol]

        question = f"What is {num1} {op_symbol} {num2}? "
        answer = operation(num1, num2)

        return question, answer

    def verify(self):
        """Run CAPTCHA verification"""
        print("\n CAPTCHA Verification")
        question, correct_answer = self.generate_captcha()

        start_time = time.time()
        try:
            user_answer = int(input(question))
        except ValueError:
            print(" Invalid input. Access Denied.")
            return False

        end_time = time.time()
        response_time = end_time - start_time

        # Basic time check (optional bot detection)
        if response_time < 1:
            print(" Response too fast. Possible bot detected.")
            return False

        if user_answer == correct_answer:
            print(" CAPTCHA Passed. You are human!")
            return True
        else:
            print(" Incorrect answer. Access Denied.")
            return False


if __name__ == "__main__":
    captcha = SimpleCaptcha()
    captcha.verify()
