name = input("enter your name")
print("hello",name)
age = int(input("enter your age "))
print("welcome to the site to move further I would like to know few things about your daily live")
class smoke:
    def __init__(self):
           self.yes = "yes"
           self.no = "no"
    def habit(self):
           ask = input("do you smoke ??")
           if ask == "yes":
            print("damages the lungs and can cause breathing problem \n increases risk of lung cancer \n")
            print("causes heart disease \n weakens the immune system \n")
            print("leads to yellow teeth and gum disease\n reduces stamina and physical fitness")
           else :
            print("good ")
s1 = smoke()
class  water:
        def __init__(self):
           self.yes = "yes"
           self.no = "no"
        def drink(self):
            ask=input("Do you drink 4L of water dialy \n ")
            if ask== "yes":
               print("Maintain this habit")
            elif ask== "no" :
               print("you can expirence headache , dizziness \n")
               print("consipation \n")
               print("kidney problems \n")
               print("dehydration \n")
w1 = water()
class hobby:
    def __init__(self):
        self.yes = "yes"
        self.no = "no"
    def junkfood(self):
        ask= input("Do you eat junk daily enter yes or  No \n")
        if ask == "yes" :
            print("It can lead to obesity \n")
            print("digestive problems \n")
            print("weak immunity \n")
            print("Heart problems \n")
            print("can increase risk of diabetes \n")
            print("poor skin & health")
        else :
            print("good ,Having junk occasionally is okay ")
h1 =hobby()
h1.junkfood()
w1.drink()
s1.habit()

class BMI:
    def __init__(self ,weight , height):
        self.weight = weight
        self.height = height
    def calculation(self):
        cal = ( 703 * self.weight )/(self.height **2)
        if cal<18.5 :
          print("you are underweight")
        elif cal>=18.5 and cal<=24.5 :  
          print("you are a Healthy weight person")
        elif cal>=25.0 and cal<=29.9 :
          print("you are an over weight person add exercise into your life and stop eating fast food")
        else :
          print("obese add exercise into your life and stop eating fast food")
b1 = BMI(55 , 1.651)
b1.calculation()







