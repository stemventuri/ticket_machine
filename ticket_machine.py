'''
Design code to enable users to buy tickets to a show or event. Find out how many tickets they would like to buy
Make the price of the ticket dependent on the age of the person the ticket is for (e.g. tickets for children will 
be cheaper than a ticket for an adult)

Find out what added extras they would like to add to their tickets (e.g. better seating options, backstage pass etc)

Store the details for each ticket the user would like to buy in a list for all the different categories

Think about how you could make the programme most easy for the user to use. - How will they enter their choices?
How can you try and make sure the user only enters the kind of input that is being asked for?
'''


global ages
ages = []

global seats
seats = []

global backstage
backstage = []

'''A child ticket for those 16yrs old or under) is £5
   A student ticket (those 17-21yrs old) is £7
   An adult ticket (22+) is £10
   A senior citizen ticket (65's and over) is £8)
   
   It costs £10 extra per ticket for the best view
   It costs £5 extra per ticket for a good view
   There is no extra charge for a partial view
   
   It costs £20 extra per ticket for a backstage pass'''
#You can create your own prices here. How much are the different tickets going to cost?

child = 5
student = 7
adult = 10
senior = 8

best = 10
good = 5

VIP = 20

global total_cost
total_cost = 0

#Create your own welcome message here
print("welcome to the ________________ ticket machine")
num_tickets = int(input("How many tickets would you like to buy? "))


# Repeat this process for every ticket the user needs to buy
for x in range(num_tickets) :
    
    while True :
        print(f'Please enter details for ticket {x+1}')  # Why do we add a +1 to x? Where does Python start counting from?
        print(f'How old is person {x+1}?')
        age=int(input("Enter age: "))
        ages.append(age)

        print ("Which type of seating would they like? ")
        seating = input("Press A for best view, Press B for a good view, Press C for a partial view: ").lower()
        if seating == "a" :
            seats.append("the best")
        elif seating == "b" :   
            seats.append("a good")
        elif seating =="c" :
            seats.append("a partial")
        
        #what could you add to this bit of code to make sure the user only enters a b or c?

        print("Would you like to purchase the backstage pass for a meet and greet with your hero? It only costs £3,478.32!")
        vip = input("Press Y for yes, or N for No: ").lower()
        if vip == "y" :
            backstage.append("meet their hero")
        else :
            backstage.append("not meet their hero")
        
        print(f"Please check the details for ticket {x+1}:")
        print(f"This ticket is for a {age} year old; They want {seats[x]} view; and they have chosen to {backstage[x]}")
        correct_details = input("If all these details are correct, press 1 to continue, or any other key to re-enter the details: ")
        if correct_details == "1" :
            break

print("You have entered all your ticket details... Calculating cost")

#add code here to work out the total cost of the tickets
#Use a for loop again to work out the total price of each individual ticket and add it to a variable: total


for i in range(num_tickets) :
    if ages[i] <= 16 : 
        total_cost += child
        
    elif ages[i] >=17 and ages[x] <=21:
        total_cost += student
        
    elif ages[i] >=22 and ages[x] <65 :
        total_cost += adult
        
    elif ages[i] >=65 :
        total_cost += senior
    
    if seats[i] == "the best" :
        total_cost += best
   
    elif seats[i] == "a good" :
        total_cost += good
    
    if backstage[i] == "meet their hero" :
        total_cost += VIP

print(f' The total cost for all your tickets is: {total_cost}')
    


        
