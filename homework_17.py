#T-1
san = 0
while san <= 10:
    print(san, end=' ')
        san += 1
        
#T -2
san = 1

while san <= 20:
    if san % 2 == 0:
            print(san)
                san += 1

#T -3
san = 1

while san <= 5:
    print(san, "nin kvadrati:", san * san)
        san += 1

#T-4 
san = 10

while san >= 1:
    print(san)
        san -= 1

#T -5

while True:
    san = int(input("Son kiriting: "))

        if san > 0:
                print("Musbat son")
                    elif san < 0:
                            print("Manfiy son")
                                else:
                                        print("Dastur tugadi!")
                                                break






#T-6
names = ["Ali", "Vali", "Sardor", "Aziz", "Malika"]

for name in names:
    if name == "Sardor":
            break
                print(name)

#T -7

numbers = [5, -3, 8, -1, 10, 4]

for san in numbers:
    if san < 0:
            continue
                print(san)

#T-8
numbers = [10, 20, 30, 50, 40, 15]

jiyndi = 0

for san in numbers:
    jiyndi += san
        print(jiyndi)

            if jiyndi > 100:
                    print("Jiyndi 100 den asti!")
                            break

#T-9

while True:
    print("1. Salem")
        print("2. shigiw")

            tanlaw = input("Tanlan: ")

                if tanlaw == "1":
                        print("Salem!")

                            elif tanlaw == "2":
                                    print("Dastur toqtadi!")
                                            break




        #T -10

        sanlar = [10, -5, 20, 0, 30, -8, 40]

        for san in sanlar:
            if san < 0:
                    continue

                        if san == 0:
                                break

                                    print(san)
                                    
                
