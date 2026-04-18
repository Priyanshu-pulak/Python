class ATM:
    # __init__ is a constructor method which is used to initialize the attributes of a class when an object is created.
    '''
    -> self is a reference to the current instance of the class. It is used to access the instance variables and methods of the class. It is passed as the first parameter to all the methods of the class.
     -> self is used to differentiate between instance variables and local variables. For example, if we have a variable named pin in the __init__ method, we can use self.pin to refer to the instance variable and pin to refer to the local variable. e.g. self.pin = pin
     -> self is also used to call other methods of the class. For example, if we have a method named validate_pin, we can call it using self.validate_pin() from another method of the class.
     -> self is not a keyword in Python, it is just a convention. We can use any name instead of self, but it is recommended to use self for better readability and consistency.
     -> self is not required in static methods, as they do not have access to the instance variables and methods of the class. Static methods are defined using the @staticmethod decorator and do not take self as a parameter.
     -> In summary, self is a reference to the current instance of the class and is used to access instance variables and methods. It is a convention in Python and helps in differentiating between instance variables and local variables.
     -> In object-oriented programming (OOP), data and methods are encapsulated within classes. This means that they are bundled together and cannot directly access each other without a reference to the current instance of the class. The self parameter serves as this reference, allowing data and methods to interact with each other within the class.
        -> For example, if we have a class called Customer with an instance variable called pin and a method called validate_pin, the validate_pin method can access the pin variable using self.pin. This is because self refers to the current instance of the Customer class, allowing the method to access the instance variable.
        '''
    
    '''
    Static variables
    -> Static variables are defined inside the class but outside any method and are shared among all instances of the class. They are accessed using the class name or the
    '''
    __counter = 0

    @staticmethod
    def get_counter():
        return ATM.__counter
    
    @staticmethod
    def set_counter(new_value):
        if type(new_value) is int:
            ATM.__counter = new_value
        else:
            print("Counter must be an integer")
            
    def __init__(self):
        '''
        Instance variables
        -> Instance variables are defined inside the __init__ method and are specific to each instance of the class. They are accessed using self.variable_name. For example, in the ATM class, we have instance variables like self.__pin and self.__balance which are specific to each instance of the ATM class.
        '''
        self.__pin = ""
        self.__balance = 0
        # self.__menu()
        self.sno = ATM.__counter + 1
        ATM.__counter += 1

    def __menu(self):
        user_input = int(
            input("""
        Hello, how would you like to proceed?
        1. Enter 1 to create a new PIN
        2. Enter 2 to deposit
        3. Enter 3 to withdraw
        4. Enter 4 to check balance
        5. Enter 5 to exit\n""")
        )

        if user_input == 1:
            self.create_pin()
        elif user_input == 2:
            self.deposit()
        elif user_input == 3:
            self.withdraw()
        elif user_input == 4:
            self.check_balance()
        else:
            print("exit")

    def get_pin(self):
        return self.__pin
    
    def set_pin(self, new_pin: str):
        if type(new_pin) is not int:
            print("PIN must be a integer")
            return
            
        self.__pin = new_pin

    def create_pin(self):
        self.__pin = int(input("Enter your PIN: "))
        print("PIN created successfully")

    def deposit(self):
        temp = int(input("Enter your PIN: "))
        if temp != self.__pin:
            print("Incorrect PIN")
            return

        amount = int(input("Enter the amount to deposit: "))
        self.__balance += amount
        print(f"Amount deposited successfully. Your new balance is: {self.__balance}")

    def withdraw(self):
        temp = int(input("Enter your PIN:\t"))

        if temp != self.__pin:
            print("Incorrect PIN")
            return

        amount = int(input("Enter the amount to withdraw:\t"))

        if amount > self.__balance:
            print("Insufficient balance")
            return

        self.__balance -= amount
        print(f"Amount withdrawn successfully. Your new balance is: {self.__balance}")

    def check_balance(self):
        temp = int(input("Enter your PIN:\t"))

        if temp != self.__pin:
            print("Incorrect PIN")
            return

        print(f"Your current balance is: {self.__balance}")

if __name__ == "__main__":
    '''
    reference variable -> a variable that holds the reference to an object in memory. It allows us to access the attributes and methods of the object using the reference variable. e.g. sbi is a reference variable that holds the reference to the ATM object created by calling the ATM() constructor. We can use sbi to access the attributes and methods of the ATM class.
    '''
    '''
    obj of python class is mutuable like list, dict, set etc.
    -> Inside set we can only store immutable objects like int, float, str, tuple etc. We cannot store mutable objects like list, dict, set etc. inside a set because they are not hashable and cannot be used as keys in a set.
    if we send mutuable object as an argument to a function, then the changes made to the object inside the function will reflect outside the function as well. This is because both the reference variable and the parameter variable in the function point to the same object in memory. So, if we change the value of the object using either of the variables, it will affect both variables as they refer to the same object.
    if we send immutable object like tuples as an argument to a function, then the changes made to the object inside the function will not reflect outside the function. This is because when we try to change the value of an immutable object, a new object is created in memory and the reference variable now points to the new object. So, the original object remains unchanged and the changes do not affect the original reference variable.
    '''
    
    sbi = ATM()
