import random
worp = 0
teller = 0
while(worp < 12):
    number1 = random.randint(1,6)
    number2 = random.randint(1,6)
    worp = number1 + number2
    teller += 1
    print(str(worp) + " gegooid na " + str(teller) + " worpen")  