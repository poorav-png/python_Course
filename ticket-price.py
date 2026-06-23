print("======== poorav movie hall  ========")


print('''The price of the tickets are
            Adults   --- 700 inr
            Teenager --- 600 inr
            Children --- 400 inr''')




ticket=int(input("How many ticket you want to purchase : "))

adult = int(input("How many adults are there whose age is above 18 years : "))
teenager = int(input("How many teenager are there whose age is above 12 years : "))
child=int(input("How many children are there whose age is below 12 years : "))

moviesuggestion=input("Do you want us to suggest some movies - ")

if moviesuggestion == "no" :
    print("")
else : 
    print("Some of the trending movies are - Spider-man : Brand New day , Avengers : Doomsday ")

movie = input("Enter your movie name : ")

adultprice= adult * 700
teenagerprice=teenager * 600
childprice = child * 400

total=adultprice+teenagerprice+childprice

print("The total price of the tickets are ",total)