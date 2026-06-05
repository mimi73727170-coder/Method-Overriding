class Animal :
    def sound(self) :
        print("Animal makes a sound")

class Dog(Animal) :
    def sound(self) :
        print("Dog barks")

dog1 = Dog()
dog1.sound()

class Bird :
    def fly(self) :
        print("Bird is flying")

class Eagle(Bird) :
    def fly(self) :
        print("Eagle flies very high") 

eagle1 = Eagle()
eagle1.fly()

class person :
    def work(self) :
        print("Person is working")

class Teacher(person) :
    def work(self) :
        print("Teacher is teaching") 

teacher1 = Teacher()
teacher1.work()