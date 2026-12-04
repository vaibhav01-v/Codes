nums=[10, 55, 32, 75,90, 41,68]
nums1=[11,20,3,40,20,30,70,88,92]
nums2=[44,55,66,33,110]

print("Welcome to our functions.....")
print("Press 1 for of  list first .....")
print("Press 2 for of  list Second .....")
print("Press 3 for of  list third .....")



user=int(input("Enter your choice ......"))

if(user==1):
    print("Press 1 for addtion of all list.....")
    print("Press 2 for substraction of all list.....")
    print("Press 3 for multiplication of all list.....")
    print("Press 4 for Division of all list.....")
    print("Press 5 for Square of all List......")
    print("Press 6 for Cube of all List......")

    user=int(input("Enter your choice ......"))
    if (user==1):
        def addition():
            user=int(input("Enter your no....."))
            result=list(map(lambda a:a+user,nums))
            print(result)
            return result
        addition()
    elif (user==2):
        def substraction():
            b=int(input("Enter the the no.."))
            result=list(map(lambda a:a-b,nums))
            print(result)
            return result
        substraction()
    elif user==3:
        def multiplication():
            user=int(input("Enter the no....."))
            multiplication=list(map(lambda a:a*user,nums))
            return print(multiplication)
        multiplication() 
    elif user==4:
        def divison():
            user=int(input("Enter the no....."))
            divison=list(map(lambda a:a/user,nums))
            return print(divison)
        divison()
    elif user==5:
        def square():
            # user=int(input("Enter the no....."))
            square=list(map(lambda a:a/a,nums))
            return print(square)
        square()
    # elif user==5:
    #     def square():
    #         user=int(input("Enter the no....."))
    #         square=list(map(lambda a:a/a,nums))
    #         return print(square)
    #     square()
    elif user==6:
        def cube():
            # user=int(input("Enter the no....."))
            cube=list(map(lambda a:a*a*a,nums))
            return print(cube)
        cube()
elif (user==2):
    print("Press 1 for addtion of all list.....")
    print("Press 2 for substraction of all list.....")
    print("Press 3 for multiplication of all list.....")
    print("Press 4 for Division of all list.....")
    print("Press 5 for Square of all List......")
    print("Press 6 for Cube of all List......")

    user=int(input("Enter your choice ......"))
    if (user==1):
        def addition():
            user=int(input("Enter the no....."))
            result=list(map(lambda a:a+user,nums1))
            print(result)
            return result
        addition()
    elif (user==2):
        def substraction():
            b=int(input("Enter the the no.."))
            result=list(map(lambda a:a-b,nums1))
            print(result)
            return result
        substraction()
    elif user==3:
        def multiplication():
            user=int(input("Enter the no....."))
            multiplication=list(map(lambda a:a*user,nums1))
            return print(multiplication)
        multiplication() 
    elif user==4:
        def divison():
            user=int(input("Enter the no....."))
            divison=list(map(lambda a:a/user,nums1))
            return print(divison)
        divison()
    elif user==5:
        def square():
            # user=int(input("Enter the no....."))
            square=list(map(lambda a:a/a,nums1))
            return print(square)
        square()
    # elif user==5:
    #     def square():
    #         user=int(input("Enter the no....."))
    #         square=list(map(lambda a:a/a,nums))
    #         return print(square)
    #     square()
    elif user==6:
        def cube():
            cube=list(map(lambda a:a*a*a,nums1))
            return print(cube)
        cube()
elif (user==3):
    print("Press 1 for addtion of all list.....")
    print("Press 2 for substraction of all list.....")
    print("Press 3 for multiplication of all list.....")
    print("Press 4 for Division of all list.....")
    print("Press 5 for Square of all List......")
    print("Press 6 for Cube of all List......")

    user=int(input("Enter your choice ......"))
    if (user==1):
        def addition():
            user=int(input("Enter the no....."))
            result=list(map(lambda a:a+user,nums2))
            print(result)
            return result
        addition()
    elif (user==2):
        def substraction():
            b=int(input("Enter the the no.."))
            result=list(map(lambda a:a-b,nums2))
            print(result)
            return result
        substraction()
    elif user==3:
        def multiplication():
            user=int(input("Enter the no....."))
            multiplication=list(map(lambda a:a*user,nums2))
            return print(multiplication)
        multiplication() 
    elif user==4:
        def divison():
            user=int(input("Enter the no....."))
            divison=list(map(lambda a:a/user,nums2))
            return print(divison)
        divison()
    elif user==5:
        def square():
            # user=int(input("Enter the no....."))
            square=list(map(lambda a:a/a,nums2))
            return print(square)
        square()
    # elif user==5:
    #     def square():
    #         user=int(input("Enter the no....."))
    #         square=list(map(lambda a:a/a,nums))
    #         return print(square)
    #     square()
    elif user==6:
        def cube():
            cube=list(map(lambda a:a*a*a,nums2))
            return print(cube)
        cube()
else:
    print("Thank You......")