import random
tafel = int(input("Welke tafel wil je oefenen?"))
teller = 0
score = 0
while teller < 10:
    factor = random.randint(1,10)
    antwoord = factor * tafel
    invoer = int(input("Hoeveel is " + str(factor) + " x " + str(tafel) + "?"))
    if(invoer == antwoord):
        score += 1
    teller += 1
print("Je score is: " + str(score))