# def average(a=1,b=2):
#     print("your average number is ",(a+b)/2)

#average()#this called to the default arrguament
#average(4,5)
# average(6)# this is a value of a 
# average(b=3)# this a callig to the value of b ;

# def name(fname ,mname = "kanhaiya",lname = "whatstone"):
#     print("hello",fname,mname,lname)

# name(mname = "kanha",lname = "kumar")//this this genrate to the required arguament error 

#variable length argument

def average(*number):
    sum = 0
    for i in number:
        sum = sum+i
    #print("average is : ",sum/len(number))
    return sum/len(number)
c = average(1,2,34,45,56,567)
print(c)