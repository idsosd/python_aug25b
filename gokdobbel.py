import random
dobbelsteen = ["1", "2", "3", "4", "5", "6"]
worp = 1
gok = 313
while (worp != gok):
#laat een random dobbelsteengetal genereren: sla dit op in een variabele worp
    worp = random.randint(1,6)
#geef de gebruiker de mogelijkheid om iets in te voeren: sla op in variable gok
    gok = int(input("Wat is je gok"))
#vergelijk worp en gok: als worp = gok 'HOERA' anders 'sukkel'
    if worp == gok:
        print("Je hebt goed gegokt")
    else:
        print("Je hebt fout gegokt")    