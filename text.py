class voter:
    def __init__(self, name, age, citizenship, id_number):
       self.name = name
       self.age = age
       self.citizenship = citizenship
       self.id_number = id_number
    def welcome(self):
        print(f"Welcome {self.name}! your ID is {self.id_number}. "
              f"you are {self.age} years old and citizen of  {self.citizenship}.")
    def citizenship(self):
        if self.citizenship.lower() == "indian":
            print(f"{self.name} is an Indian citizen and is eligible to vote.")
        else:
            print(f"{self.name} is not an Indian citizen and is not eligible to vote.")
voter1= voter("siri", 18, "USA", "082")
voter1.welcome()
voter1.citizenship_check()
