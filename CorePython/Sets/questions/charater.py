char='a'
while char<='z':
    
    if (char == 'm'):
        char=chr(ord(char)+1)
        continue
    print(char,end=" ")
    # if char=='z':
    #     print("stop")
    #     break
    char=chr(ord(char)+1)
    