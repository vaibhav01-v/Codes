heroes=["iron man","super man","Bat Man","Thor",]
i=0
while i<len(heroes):
    if heroes[i] == "Bat Man":
        i+=1
        continue
    print(heroes[i]) 
    i+=1
   