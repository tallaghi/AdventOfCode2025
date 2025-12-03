def runDay(input):
    
    input = [i.replace("\n","").split("   ") for i in input]
    p1Arr = []
    p1 = 0
    p2Arr = []
    p2 = 0
    print("Part 1")
    for i in input:
        #print(i)
        split=i[0].split('-')
        start=int(split[0])
        end=int(split[1])
        iter=start
        while(iter<=end):            
            iterstr=str(iter)
            iterstrlen=len(iterstr)
            if(iterstrlen > 1):
                if(iterstrlen & 1 == 0):                
                    mid=iterstrlen//2
                    if(iterstr[:mid]==iterstr[mid:]):
                        p1Arr.append(iter)
                divisors=find_divisors(iterstrlen)
                dlen=len(divisors)
                #square
                if(dlen & 1 != 0):
                    mid=dlen//2
                    divisors.insert(mid,divisors[mid])
                    dlen=len(divisors)
                for d in range(dlen-1):
                    #print(iterstr[:divisors[d]])
                    #print(iterstr[:divisors[d]]*divisors[(dlen-1)-d])
                    #print(iterstr)
                    if(iterstr[:divisors[d]]*divisors[(dlen-1)-d] == iterstr):
                        p2Arr.append(iter)
                        break
            iter = iter + 1
            
        print(p1Arr)
        p1=sum(p1Arr)


    print(p1)
    
    print(p2Arr)
    p2=sum(p2Arr)
    print("Part 2")
    print(p2)

def find_divisors(n):
    """Finds all divisors of a given number n."""
    divisors_list = []
    # Loop from 1 up to and including the number n
    for i in range(1, n + 1):
        # Check if there is no remainder
        if n % i == 0:
            divisors_list.append(i)
    return divisors_list