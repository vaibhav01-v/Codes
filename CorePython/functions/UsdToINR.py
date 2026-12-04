# dict={U}
# # def moneyconverter(ammount):
# #     choice=int(input("Enter your Cureency..."))
# #     if choice==inr:

count=0
while True:
    print("Press 1 for  Indain ₹ ")
    print("Press 2 for  Usa $ ")
    print("Press 3 for  Dhiram  ")
    user=int(input("Enter Your Currency..."))
    if user==1:
        print("Press 1 for Indian to USA")
        print("Press 2 for Indian to Diram")
        print("Press 1 for Indian to china")
        user=int(input("Enter your Currency...."))
        if user == 1:
            def convertr(usa=95):
                indianAmmount=int(input("Enter Your ammount..."))
                convertAmmount=indianAmmount*usa
                print(convertAmmount)
                return convertAmmount
            convertr()
        elif user == 2:
            def convert(dirham=25.23):
                indianAmmount=float(input("Enter your Indain Amount :"))
                convertAmmount=indianAmmount*dirham
                return print(convertAmmount)
            convert()
        elif user ==3 :
            def convert(china=0.072075):
                indianAmmount=float(input("Enter the Indian Ammount :"))
                convertAmmount=(indianAmmount/100)*china
                return print(convertAmmount)
            convert()
        elif user==4:
            print("Its loading Try After Some time ........")
        else:
            print("Not currency Avilable ......")
    elif user==2:
        print("Press 1 for USA to Indian")
        print("Press 2 for usa to Dirham")
        print("Press 3 for usa to china")
        user=int(input("Enter your Currency...."))
        if user ==1:
            def convert(inr=92.65):
                usaAmmount=float(input("Enter your Ammount :"))
                convertAmmount=usaAmmount*inr
                return print(convertAmmount)
            convert()
        elif user==2:
            def convert(dirham=3.67):
                usaAmmount=float(input("Enter your Ammount :"))
                convertAmmount=usaAmmount*dirham
                return print(convertAmmount)
            convert()
        elif user==3:
            def convert(chana=6.68):
                usaAmmount=float(input("Enter your Ammount :"))
                convertAmmount=usaAmmount*china
                return print(convertAmmount)
            convert()
        elif user==4:
            print("Its loading Try After Some time ........")
        else:
            print("Not currency Avilable ......")
    elif user==3:
        print("Press 1 for China to Indian")
        print("Press 2 for China to Dirham")
        print("Press 3 for China to Usa")
        user=int(input("Enter your Currency ..."))
        if user==1:
            def convert(inr=13.79):
                usaAmmount=float(input("Enter your Ammount :"))
                convertAmmount=usaAmmount*inr
                return print(convertAmmount)
            convert()
        elif user==3:
            def convert(usa=0.14975):
                usaAmmount=float(input("Enter your Ammount :"))
                convertAmmount=usaAmmount*usa
                return print(convertAmmount)
            convert()
        elif user==2:
            def convert(dirham=0.55):
                usaAmmount=float(input("Enter your Ammount :"))
                convertAmmount=usaAmmount*dirham
                return print(convertAmmount)
            convert()
        elif user==4:
            print("Its loading Try After Some time ........")
        else:
            print("Not currency Avilable ......")
        count +=1
        if count <=5:
            print("Your lim it is over a day..")
            break