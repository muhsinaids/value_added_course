try :
    i= int(input("enter number 1"))
    j = int(input("enter number 2"))
    
    num = i/j
except ZeroDivisionError:
    print("error occured")
else :
    print("result",num)
finally :
    print("finally block ")

