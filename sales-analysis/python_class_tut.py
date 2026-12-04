class DataValidator:
    def __init__(self):
        self.errors = [] # create the list of errors for each datavalidator
    
    def validate_email(self, email):
        if "@" not in email:
            self.errors.append(f"Invalid email: {email}") # append error data in errors list
            return False
        return True
    
    def validate_age(self, age):
        if age < 0 or age > 150:
            self.errors.append(f"Invalid age: {age}")
            return False
        return True
    
    def get_errors(self):
        return self.errors

# Use the validator
validator = DataValidator()

# Notice: we don't pass self, just the email
validator.validate_email(email="bad-email@gmail.com")
validator.validate_age(age=200)

# Or using positional arguments
validator.validate_email("another-bad-email")
validator.validate_age(150)

print(validator.get_errors())
# ['Invalid email: bad-email', 'Invalid age: 200', 'Invalid email: another-bad-email']

class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        print("Bark!")

jerry = Dog(name="Jerry")
jerry.name
jerry.bark()

# example of inheritance

# Parent class - general animal
class Animal: # Animal is parent class
    def __init__(self, name):
        self.name = name
    
    def eat(self):
        return f"{self.name} is eating"
    
    def sleep(self):
        return f"{self.name} is sleeping"

# Child class - specific animal
class Dog(Animal): # dog class inheritant animal
    def bark(self):
        return f"{self.name} says woof!"

# Create a dog - using positional argument
my_dog = Dog("Buddy")
# Or with named argument
my_dog2 = Dog(name="Max")

my_dog3 = Dog(name="Rozer")


# Dog can do animal things (inherited)
print(my_dog.eat())    # Buddy is eating
print(my_dog.sleep())  # Buddy is sleeping

# Dog can also do dog things
print(my_dog.bark())   # Buddy says woof!

print(my_dog2.bark()) # Max says woof

print(my_dog3.bark()) # rozar bark