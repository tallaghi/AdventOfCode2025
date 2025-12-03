def runDay(input):
    
    input = [i.replace("\n","").split("   ") for i in input]
    dial = 50
    p1 = 0
    p2 = 0 #5892
    print("Part 1")
    for i in input:
        direction = i[0][0]
        num = int(i[0][1:])
        if(direction == "L"):
            num = num*-1
        
        #if(i[0] == 'L974'):
            #print(i[0])
        #print(num)

        newDial = dial + num
        
        #print(newDial)

        while(newDial < 0):
            newDial = newDial + 100
            #if(newDial != 0):
            p2 = p2+1

        while(newDial >= 100):
            newDial = newDial - 100
            #if(newDial != 0):
            p2 = p2+1
        
        #print(newDial)
        #print('p2 ' + str(p2))
        dial = newDial
        if(dial == 0):
            p1 = p1 + 1

    print(p1)
    print("Part 2")
    print(p2)