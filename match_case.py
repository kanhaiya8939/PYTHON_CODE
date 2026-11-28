x = int(input("enter your number please : "))

match x:
    case 0:
        print("my name is kanhaiya")
    case 4: 
        print("yes this is a for actual")
    case _ if x!=32 : 
        print(x,"is not 32\n")
    case _ if x!=34 : 
        print(x,"not a 34 ") 
    case _ :
        print(x)
       