class students:
  def __init__(self, name):
    self.name = name

  def show(self):
    print("Hi", self.name)


s1 = students("Ashok")
s1.show()


class car:
  def __init__(self, brand, color):
    self.brand = brand
    self.color = color

  def describe(self):
    print(self.color, self.brand)


car1 = car("Toyota", "red")
car2 = car("BMW", "black")
car1.describe()
car2.describe()


# ------------ Understanding __init__ and self ------------
class customer:
  def __init__(self):
    self.value = 0

  def add(self):
    self.value += 1


a = customer()
b = customer()
a.add()
b.add()
a.add()
print(a.value, b.value)


# ------------ Instance vs Class Attribute ------------
class school:
  school_name = "ABC Public School"  # Class attribute (shared by all objects)

  def __init__(self, student_name):
    self.student_name = student_name  # Instance attribute (unique per object)


st1 = school("Rohan")
st2 = school("Priya")
print(st1.student_name, "-", st1.school_name)
print(st2.student_name, "-", st2.school_name)


# ------------ Class and Object ------------
class human:
  def __init__(self, name, age, gender):
    self.name = name
    self.age = age
    self.gender = gender

  def display_info(self):
    print("Name:", self.name)
    print("Age:", self.age)
    print("Gender:", self.gender)

  def update_detail(self, new_name, new_gender):
    self.name = new_name
    self.gender = new_gender


tarzen = human("Tarzen", 30, "Male")
tarzen.display_info()
tarzen.update_detail("aayushi", "Female")
tarzen.display_info()


# ------------ Change the property of an object ------------
sherlock = human("Sherlock Holmes", 35, "Male")
sherlock.display_info()
sherlock.age = 36  # Direct property modification
print("Updated Sherlock Age:", sherlock.age)


# ------------ Car Class with Discount ------------
print(
    "--------------------------------------------car"
    " class----------------------------------"
)


class car:
  def __init__(self, model, brand, fuel_type, price):
    self.model = model
    self.brand = brand
    self.fuel_type = fuel_type
    self.price = price

  def car_detail(self):
    print("Model:", self.model)
    print("Brand:", self.brand)
    print("Fuel Type:", self.fuel_type)
    print("Price:", self.price)

  def discount_price(self, discount):
    discounted_price = self.price - (self.price * discount / 100)
    return discounted_price


c1 = car("Camry", "Toyota", "Petrol", 71999.1)
c1.car_detail()
print("Discounted Price:", c1.discount_price(10))


# ------------------------- Inheritance ----------------------------------
print(
    "--------------------------------------------inheritance----------------------------------"
)


# 1. Single inheritance code using constructor
class Animal:
  def __init__(self, name):
    self.name = name

  def speak(self):
    print(f"{self.name} speaks")


class Dog(Animal):
  def __init__(self, name, breed):
    super().__init__(name)
    self.breed = breed

  def speak(self):
    print(f"{self.name} barks")

  def display_breed(self):
    print(f"{self.name} is a {self.breed}")


d1 = Dog("Bruno", "Labrador")
d1.speak()
d1.display_breed()


# 2. Multiple / Hybrid inheritance code using constructor (FIXED)
class Animal:
  def __init__(self, name, **kwargs):
    super().__init__(**kwargs)
    self.name = name

  def speak(self):
    print(f"{self.name} speaks")


class Dog(Animal):
  def __init__(self, breed, **kwargs):
    super().__init__(**kwargs)
    self.breed = breed

  def speak(self):
    print(f"{self.name} barks")

  def display_breed(self):
    print(f"{self.name} is a {self.breed}")


class Cat(Animal):
  def __init__(self, color, **kwargs):
    super().__init__(**kwargs)
    self.color = color

  def speak(self):
    print(f"{self.name} meows")

  def display_color(self):
    print(f"{self.name} is {self.color}")


class DogCat(Dog, Cat):
  def __init__(self, name, breed, color):
    super().__init__(name=name, breed=breed, color=color)

  def display_info(self):
    self.display_breed()
    self.display_color()


s1 = DogCat("Buddy", "Golden Retriever", "Brown")
s1.speak()
s1.display_info()


# 3. Multilevel inheritance code using constructor
class Animal:
  def __init__(self, name):
    self.name = name

  def speak(self):
    print(f"{self.name} speaks")


class Dog(Animal):
  def __init__(self, name, breed):
    super().__init__(name)
    self.breed = breed

  def speak(self):
    print(f"{self.name} barks")

  def display_breed(self):
    print(f"{self.name} is a {self.breed}")


class Bulldog(Dog):
  def __init__(self, name, breed, size):
    super().__init__(name, breed)
    self.size = size

  def display_size(self):
    print(f"{self.name} is a {self.size} bulldog")


e1 = Bulldog("Max", "Bulldog", "Medium")
e1.speak()
e1.display_size()



# ------------------------- Hierarchical Inheritance -------------------------
# One parent class (Animal) inherited by multiple child classes (Dog, Cat)
print("-------------------- Hierarchical Inheritance --------------------")


class Animal:
  def __init__(self, name):
    self.name = name

  def speak(self):
    print(f"{self.name} speaks")


class Dog(Animal):
  def __init__(self, name, breed):
    super().__init__(name)
    self.breed = breed

  def speak(self):
    print(f"{self.name} barks")

  def display_breed(self):
    print(f"{self.name} is a {self.breed}")


class Cat(Animal):
  def __init__(self, name, color):
    super().__init__(name)
    self.color = color

  def speak(self):
    print(f"{self.name} meows")

  def display_color(self):
    print(f"{self.name} is {self.color}")


d1 = Dog("Bruno", "Labrador")
d1.speak()
d1.display_breed()

c1 = Cat("Whiskers", "White")
c1.speak()
c1.display_color()


# ------------------------- Hybrid Inheritance -------------------------
# Combination of Hierarchical (Animal -> Dog, Cat) and Multiple (Dog, Cat -> DogCat)
print("\n-------------------- Hybrid Inheritance --------------------")


class Animal:
  def __init__(self, name, **kwargs):
    super().__init__(**kwargs)
    self.name = name

  def speak(self):
    print(f"{self.name} speaks")


class Dog(Animal):
  def __init__(self, breed, **kwargs):
    super().__init__(**kwargs)
    self.breed = breed

  def speak(self):
    print(f"{self.name} barks")

  def display_breed(self):
    print(f"{self.name} is a {self.breed}")


class Cat(Animal):
  def __init__(self, color, **kwargs):
    super().__init__(**kwargs)
    self.color = color

  def speak(self):
    print(f"{self.name} meows")

  def display_color(self):
    print(f"{self.name} is {self.color}")


class DogCat(Dog, Cat):
  def __init__(self, name, breed, color):
    super().__init__(name=name, breed=breed, color=color)

  def display_info(self):
    self.display_breed()
    self.display_color()


h1 = DogCat("Buddy", "Golden Retriever", "Brown")
h1.speak()  # Calls Dog.speak() due to MRO (Dog comes before Cat)
h1.display_info()




#the super function is used to call the constructor of the parent class in a child class. It allows you to access and initialize attributes and methods from the parent class, ensuring that the child class inherits the properties and behaviors of its parent. This is particularly useful in cases of multiple inheritance, where you want to ensure that all parent classes are properly initialized.

#disadvantages of inheritance:
# 1. Increased Complexity: Inheritance can lead to complex class hierarchies, making it difficult to understand and maintain the code.
# 2. Tight Coupling: Child classes are tightly coupled to their parent classes, which can make changes in the parent class affect the child classes unexpectedly.