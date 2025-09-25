#ef greet():
 #   print("hello world")
#greet()

#def my_function(name):
#    print("hello",name)
#my_function("world")

#def add(a,b):
#  print("sum is: ",a+b)
#add(5,10)

#def introduce(name,age):
#    print(f"my name is{name},my age is{age}")
#introduce(name ="jagan",age =18)

#def my_function(name ="guest"):
#print("hello",name)
#my_function()

#x = 100
#def func():
 #   y = 50
#    print("inside function,x=",x)
 #   print("inside function,y=",y)
#func()
#print("outside function,x=",x)
#print(y)

#def function(a,b):
#    print(a*b)
#function(8,3)

#num = int(input("enter a num: "))
#def func(num):
 #   if num%2==0:
 #       print("even")
 #   else:
 #       print("odd")
#func(num)


#def func(a,b,c):
 #   if (a>b>c or a>c>b):
 #       print("a")
 #   if(b>a>c or b>c>a):
 #       print("b")
 #   if(c>a>b or c>b>a):
#        print("c")
#func(6,9,12)


#name = input("enter name: ")
#def func(name):
#    print(name[::-1])
#func(name)

#a = int(input("enter number: "))
#def func(n):
 #   result = 1
 #       result*=i
 #   print(result)
#func(a)


#name = input("enter your name")
#def func(name):
#   vowels = "aeiouAEIOU"
#count = 0
#   for char in name:
#      if char in vowels:
#        count+= 1
#   print(count)
#func(name)

#def square(x):
 #   return x*x
#numbers = [1,2,3,4,5]
#squared = list(map(square,numbers)) 
#print(squared)

#def cube(x):
#    return x*x*x
#numbers = [1,2,3,4,5]
#cubed = list(map(cube,numbers))
#print(cubed)


#def is_even(x):
#    return x%2==0
#numbers = [1,2,3,4,5,6]
#even_numbers = list(filter(is_even,numbers))
#print(even_numbers)

#from functools import reduce
#def add(x,y):
#    return x+y
#numbers = [1,2,3,4,5]
#sum_numbers = reduce(add,numbers)
#print(sum_numbers)

