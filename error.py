 #import array
#num = array.array("i",[1,2,3,4,5])
#print(sum(num))
#print((sum(num))/len(num))

#num = int(input("enter a number"))
#list = [1,2,3,4,5,6]
#if num in list:
#    print("present")
#else:
#    print("absent")

#marks = int(input("enter your marks: "))
#if marks<=35:
#   print("fail")
#elif marks<=60:
#   print("pass")
#elif marks<=84:
#elif marks<=100:
#       print("distinction")
#        print("error")         



#try:
 #x = 10/0
#except ZeroDivisionError:
#   print(" cannot divide by 0")
#finally:
 # print("program ended")         


#try:
 #     num=int("abc")
#except ValueError:
#      print("invalid number")
#     print("connot divide by zero")
#finally:
#     print("done")

try:
     f=open("data.txt")
except Exception as e:
     print("error:,e")
finally:
     print("file handling,attempted")
