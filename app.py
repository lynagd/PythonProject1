# print('Lyna')
# print('o----')
# print(' ||||')
# print('*' * 10)

# price = 10
# price = 20
# rating = 4.9
# name= 'Lyna'
# is_published = True
# print (price)
# print (rating)
# print (name)
# print (is_published)

# name = 'John Smith'
# age = 20
# is_new = True

# name = input('What is your name? ')
# print('Hi '+name)
# fave_color = input('What is your favorite color? ')
# print(name + ' likes ' + fave_color)

# birth_year = input('Birth year : ')
# print(type(birth_year))
# age = 2026 - int(birth_year)
# print(type(age))
# print(age)

# weight = float(input('weight : '))
# in_pounds=weight * 2.20462
# print('Your weight in pounds is : ' + str(in_pounds))
# print(f'Your weight in pounds is : {in_pounds}')

# course = "Python's course for beginners"
# course = 'Python for "beginners"'
# print(course[0])
# print(course[-1])
# print(course[0:3])
# print(course[:])
# print(course[0:])
# print(course[:5])

# course = '''

# Hi Lyna
# here is our first email.
# ty

# '''
# print(course)

# name = 'Jennifer'
# print(name[1:-1])

# first = 'Lyna'
# last = 'GD'

# message = first + ' [' + last + '] is a coder '
# msg = f'{first} [{last}] is a coder'
# print(message)
# print(msg)

# course = 'Python for Beginners'
# print(len(course))
# print(course.upper())
# print(course)
# print(course.lower())
# print(course.find('p'))
# print(course.find('Beginners'))
# print(course.replace('Beginners', 'Absolute Beginners'))
# print( 'Python' in course)

# print(10-3)
# print(10+3)
# print(10*3)
# print(10/3)
# print(10//3) 
# print(10%3)
# print(10**3)
# x=10
# x+=3
# print(x)
# x-=3
# print(x)

# x = 10 + 3 * 2 * 2**3
# print(x)
# x = (10 + 3) * 2 * 2**3
# print(x)
# x= (2+3) * 10 - 3
# print(x)

# import math
# x = 2.9
# print(round(x))
# print(abs(-2.9))

# print(math.ceil(x))
# print(math.floor(x))

# is_hot = False
# is_cold = True

# if is_hot:
#   print("It's a hot day!")
#   print("Drink plenty of water.")
# elif is_cold:
#   print("It's a cold day.")
#   print("Wear warm clothes.")
# else:
#   print("It's a lovely day.")
# print("Enjoy your day!")

# price_house = 1000000
# has_good_credit = True

# if has_good_credit:
#   down_payment = 0.1*price_house
#   print(f"Your down payment is : ${down_payment}")
# else:
#   down_payment = 0.2*price_house
#   print(f"Your down payment is : ${down_payment}")

# name = input("What's your name? ")

# if len(name)<3:
#   print("Name must be at least 2 characrers")
# elif len(name)>50:
#   print("Name can be a maximum of 50 characters")
# else:
#   print("Name looks good")

# weight = float(input("What is your weight? "))
# unit = input("(L)bs or (K)g : ")

# if unit.upper() == 'L':
#   conv= weight*0.45
#   print(f"You are {conv} kilos ")
# else:
#   conv=weight*2.20462
#   print(f"You are {conv} pounds ")

# i=0
# while i<3:
#   guess = int(input("Guess : "))
#   i+=1
#   if(guess==9):
#     print('You won!')
#     break
# #used when while is complete and without hitting the break statement
# else: 

# start = False
# command = ""
# while True:
#   command = input(">").lower()
#   if(command=='start'):
#     if start:
#       print("Car is already started!")
#     else:
#       start = True
#       print("Car started...Ready to go!")
#   elif(command=='stop'):
#     if not start:
#       print("Car is already stopped!")
#     else:
#       start = False
#       print("Car stopped.")
#   elif(command == 'help'):
#     print("""
# start - to start the car
# stop - to stop the car
# quit - to exit
#           """)
#   elif(command=='quit'):
#     break
#   else:
#    print("I don't understand that...")

# prices = [10, 20, 30]
# total = 0
# for price in prices:
#   total += price
# print(f"Total : {total}")

# for x in range(4):
#   for y in range(3):
#     print(f"({x}, {y})")

# numbers = [1, 1, 1, 5]
# for x_count in numbers:
#   output =""
#   for count in range (x_count):
#     output += "x"
#   print(output)

# list = [2, 1, 5, 3, 0, 7, 4]
# max = list[0]

# for number in list:
#   if number >max:
#     max = number
# print(max)

# matrix = [
#   [1, 2, 3],
#   [4, 5, 6],
#   [7, 8, 9]
# ]

# print(matrix[0][1])

# for row in matrix:
#   for item in row:
#     print(item)

# numbers = [5, 2, 1, 7, 4]
# numbers.append(20)
# print(numbers)

# numbers.insert(0, 10)
# print(numbers)

# numbers.remove(5)
# print(numbers)

# numbers.clear()
# print(numbers)

# numbers = [5, 2, 1, 7, 4]
# x=numbers.pop()
# print(numbers)
# print(x)

# print(numbers.index(7))

# print(30 in numbers)

# numbers = [5, 2, 5, 1, 7, 4]
# print(numbers.count(5))
# numbers.sort()
# print(numbers)
# numbers.reverse()
# print(numbers)

# numbers2 = numbers.copy()
# numbers.append(10)
# print(numbers)
# print(numbers2)

# numbers = [5, 2, 5, 1, 7, 5]
# print(numbers)
# for number in numbers:
#   i=numbers.index(number)+1
#   while(i <len(numbers)):
#     if number==numbers[i]:
#       numbers.remove(numbers[i])
#     i+=1
# print(numbers)

#solution
# numbers = [5, 2, 5, 1, 7, 5]
# uniques=[]
# for number in numbers:
#   if number not in uniques:
#     uniques.append(number)
# print(uniques)

# numbers = (1, 2, 3)
# # numbers[0]=10
# print(numbers[0])

# coordinates = (1, 2, 3)
# x, y, z= coordinates
# print(x,y,z)

# customer = {
#   "name" :'Lyna',
#   "age" : 21,
#   "is_verified": True
# }
# print(customer)
# print(customer["name"])
# print(customer.get("age"))
# print(customer.get('birth_date'))
# print(customer.get('birth_date', 'Aug 10 2004'))
# customer["name"]='orange'
# print(customer["name"])

# phone=input("Phone: ")
# digits_mappping = {
#   "1":"one",
#   "2":"two",
#   "3":"three",
#   "4":"four",
#   "5":"five",
#   "6":"six",
#   "7":"seven",
#   "8":"eight",
#   "9":"nine",
#   "0":"zero"
# }
# output=""
# for i in phone:
#   output+=digits_mappping.get(i,"?")+ " "
# print(output)

# message = input(">")
# words = message.split(' ')
# emojis ={
#   ":)":"😊",
#   ":(":"😞",
#   "XD":"🤣",
# }
# output=""
# for word in words:
#   output+=emojis.get(word, word)+" "
# print(output)

# def greet_user(first_name, last_name):
#   print(f'Hi! {first_name} {last_name}')
#   print("welcome")


# print("Start")
# greet_user("Lyna","Gherib Djeffal")
# calc_cost(total=50,shipping=5, discount=0)
# print("finish")

# def square(number):
#   print(number*number)

# print(square(3))

# def square(number):
#   return number*number

# print(square(3))

# def emoji_coverter(message):
#     words = message.split(' ')
#     emojis ={
#       ":)":"😊",
#       ":(":"😞",
#       "XD":"🤣",
#     }
#     output=""
#     for word in words:
#       output+=emojis.get(word, word)+" "
#     return output

# message = input(">")
# print(emoji_coverter(message))

# try:
#   age = int(input("Age:"))
#   print(age)
#   x=7/age
#   print(x)
# except ValueError:
#   print("Invalid value")
# except ZeroDivisionError:
#   print("can't devide by 0 r u stupid??")

#hdbncncj
#for why's and how's not whats
# print("sky is blue")

# class Point:
#   def __init__(self,x,y):
#     self.x=x
#     self.y=y
#   def move(self):
#     print("move")
#   def draw(self):
#     print("draw")

# point1=Point()
# point1.x=10
# point1.y=20
# print(point1.x)
# point1.draw()

# point2 = Point()
# point2.x=1
# print(point2.x)

# point = Point(10,20)

# class Person:
#   def __init__(self,name):
#     self.name=name
  
#   def talk(self):
#     print(f"Hi, I am {self.name}")

# Lyna=Person("lyna")
# Lyna.talk()

# bob = Person("Bob Smith")
# bob.talk()

#DRY

# class Animal:
#   def walk(self):
#     print("walking")

# class Dog(Animal):
#   def bark(self):
#     print("barking")

# class Cat(Animal):
#   def meow(self):
#     print("meawing")

  
# dog = Dog()
# dog.walk()
# dog.bark()
# cat=Cat()
# cat.meow()
# cat.walk()

# import converters

# print(converters.kg_to_lbs(70))

# from converters import kg_to_lbs
# print(kg_to_lbs(70))
# from utils import find_max
# numbers= [10, 3, 6, 2]
# print(f"max={find_max(numbers)}")

# import ecommerce.shipping
# ecommerce.shipping.calc_shipping()

# from ecommerce.shipping import calc_shipping
# calc_shipping()

# from ecommerce import shipping
# shipping.calc_shipping()

# import random
# for i in range(3):
#   print(random.random())
#   print(random.randint(10,20))
# members = ['John', 'Mary', 'Lyna', 'Mosh']
# print(random.choice(members))
# import random


# class Dice:
#   def roll(self):
#     d1=random.randint(1,6)
#     d2=random.randint(1,6)
#     return d1,d2
  

# dice=Dice()
# print(dice.roll())

# from pathlib import Path
#absolute path
#c:\Program Files\Microsoft
#relative path
# path1=Path('ecommerce')
# print(path1.exists())
# path2=Path('emails')
# print(path2.mkdir())
# print(path2.rmdir())
# path = Path()
# print(path.glob('*.py'))
# # *:for everything
# #*.*: for all the files
# #*.py:for sepcific files
# for file in path.glob('*'):
#   print(file)
# #selenium: pypi  package for web scrapping


# import openpyxl as xl
# from openpyxl.chart import BarChart, Reference

# cell=sheet['a1']
# cell=sheet.cell(1,1)
# print(cell.value)
# print(sheet.max_row)

# def process_workbook(filename):

#   wb=xl.load_workbook(filename)
#   sheet=wb['Sheet1']

#   for row in range(2, sheet.max_row +1):
#     cell=sheet.cell(row,3)
#     corrected_price= cell.value * 0.9
#     corrected_price_cell=sheet.cell(row,4)
#     corrected_price_cell.value=corrected_price

#   values=Reference(sheet, min_row=2, max_row=sheet.max_row,min_col=4, max_col=4)
#   chart=BarChart()
#   chart.add_data(values)
#   sheet.add_chart(chart, 'e2')
#   wb.save('filename')