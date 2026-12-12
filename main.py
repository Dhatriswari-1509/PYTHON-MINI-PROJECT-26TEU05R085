import duplicates 
lines = open("sports.txt").read().splitlines()
dups,clean = duplicates.find_duplicates(lines)
while True:
    program = input("1.show duplicates 2.save the file 3.exit:1 ")
    if program == "1":
        for i in dups:
            print("line",i,":",lines[i-1])
    elif program == "2":
        open("sports_clean.txt","w").write("\i".join(clean))
        print("saved")
    elif program == "3":
        break

