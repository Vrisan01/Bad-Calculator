
import math
#\Add logs, trig, and other stuff
# Calculator 
class Calculator():
    def addition(self, a, b):          
        return a + b
    
    def subtraction(self, a, b):
       return a - b
    
    def multiplication(self, a, b):   
        return a * b
    
    def division(self, a, b):
         if b == 0:
            print('Error: cannot divide by zero.')
         else:
            return a / b
         
    def exponents(self, a, b):
        if a == 0 and b == 0:
            print('Error: cannot raise 0 to the 0 power.')
        else:
            return a ** b

    def sin(self, a, b):
        return a * math.sin(b)

    def cos(self, a, b):
        return a * math.cos(b)
    
    def tan(self, a, b):
        return a * math.tan(b)

    def asin(self, a, b):
        return a * math.asin(b)
    
    def acos(self, a, b):
       return a * math.acos(b)
    
    def atan(self, a, b):
       return a * math.atan(b)
    
    def custom_log(self, a, b, c):
        return c *math.log(a, b, c)
    
    def ln(self, a, b, c):
        return c * math.log(b, c, a = math.e)
    
    def log10(self, a, b, c):
        return c *math.log(b, c, a = 10)
    
    def sqrt(self, a, b, c):
        return c *math.sqrt(a, b, c)
    
    def nthroot(self, a, b, c):
        return c * a ** (1/b)
    
    def factorial(self, a):
        return math.factorial(a)
           
class Interface():

    def __init__(self):
        self.calc = Calculator()
    
    def start(self):    
    
        while True:
            print(' Algebraic Functions | Factorials | Logarithmic Functions | Trig Functions | Quit ')
            choice = input('Please select on operation: ').strip().lower()
            
                 
            if choice == 'quit':
                print('Goodbye!')
                break
            
            elif choice == 'trig functions':
                while True:
                    print(' Sin | Cos | Tan | Arcsin | Arccos | Arctan | Back to Main Menu ')
                    function_choice = input('Please select a function: ').strip().lower()

                    if function_choice == 'back to main menu':
                        break

                    try:
                        print('Format: a * sin(b)')
                        num1 = float(input("Please enter your first number (Enter one is you don't want it to be multiplied): ").strip())
                        num2 = float(input('Please enter your second number: ').strip())
                
                    except ValueError:
                        print("Oops! That number is not a valid output for this function. Please try again.")
                        continue

                    if function_choice == 'sin':
                        result = self.calc.sin(num1, num2)
                        print(f'The sine of {num2} multiplied by {num1} is {result}.')
                        continue
                    
                    elif function_choice == 'cos':
                        result = self.calc.cos(num1, num2)
                        print(f'The cosine of {num2} multiplied by {num1} is {result}.')
                        continue

                    elif function_choice == 'tan':
                        result = self.calc.tan(num1, num2)
                        print(f'The tangent of {num2} multiplied by {num1} is {result}.')
                        continue

                    elif function_choice == 'arcsin':
                        result = self.calc.asin(num1, num2)
                        print(f'The arcsine of {num2} multiplied by {num1} is {result}.')
                        continue

                    elif function_choice == 'arccos':
                        result = self.calc.acos(num1, num2)
                        print(f'The arccosine of {num2} multiplied by {num1} is {result}.')
                        continue

                    elif function_choice == 'arctan':
                        result = self.calc.atan(num1, num2)
                        print(f'The arctangent of {num2} multiplied by {num1} is {result}.')
                        continue
                    else:
                        print("Invalid trigonometric function choice. Please try again.")
                        continue
            elif choice == 'algebraic functions':
                while True:
                    print(' Addition | Subtraction | Multiplication | Division | Exponents | Back to Main Menu ')
                    choice = input('Please select a function: ').strip().lower()
                    
                    
                    try:
                        print('Format: a + b ')
                        num1 = float(input('Please enter your first number: ').strip())
                        num2 = float(input('Please enter your second number: ').strip())
                
                    except ValueError:
                        print("Oops! That number is not a valid output for this function. Please try again.")
                        continue
                    
                    if choice == 'addition':
                        result = self.calc.addition(num1, num2)
                        print(f'The sum of your numbers is : {result}')
            
                    elif choice == 'subtraction':
                        result = self.calc.subtraction(num1, num2)
                        print(f'The difference between your numbers is : {result}')
                        
                    elif choice == 'multiplication':
                        result = self.calc.multiplication(num1, num2)
                        print(f'The product between your two numbers is : {result}')
                        
                    elif choice == 'division':
                        result = self.calc.division(num1, num2)
                        print(f'The quotiant between your numbers is : {result} ')
                        
                    elif choice == 'exponents':
                        result = self.calc.exponents(num1, num2)
                        if num2 > 3:
                            print(f'{num1} raised to the {num2}th power is {result}')
                        elif num2 == 3:
                            print(f'{num1} raised to the {num2}rd power is {result}')
                        elif num2 == 2:
                            print(f'{num1} raised to the {num2}nd power is {result}')
                        elif num2 == 1:
                            print(f'{num1} raised to the {num2}rd power is {result}')                        
                        else:
                            print(f'{num1} raised to the {num2}th power is {result}')
                    
                    elif choice == 'back to main menu':
                        break
            
            elif choice == 'factorials':
                try:
                        print('Format: a! ')
                    
                        num1 = int(input('Please enter the number you wish as a factorial:  ').strip())
                    
                except ValueError:
                        print("Oops! That number is not a valid output for this function. Please try again.")
                        continue
            
                print(f'The factorial of {num1} is {math.factorial(num1)}')
           
            elif choice == 'logarithmic functions':
                while True:
                    print(' Custom Logarithm | Natural Logarithm | Logarithm Base 10 | Back to Main Menu ')
                    choice = input('Please select a function: ').strip().lower()

                    try:
                        print('Format: ')
                    
                        num1 = float(input('Please enter the number you wish as a factorial:  ').strip())                        
                        num2 = float(input('Please enter the number you wish as a factorial:  ').strip())
                        num3 = float(input('Please enter the number you wish as a factorial:  ').strip())
                    
                    
                    except ValueError:
                            print("Oops! That number is not a valid output for this function. Please try again.")
                            continue
                
                    
                    if choice == 'custom logarithm':
                        print(f'The logarithm of base  is {math.log(num1)}')
                    
                    elif choice == 'natural logarithm':
                        pass
                        


                    
                    
                    
                
interface = Interface()
interface.start()


