def flips(result, n):
    if n==0:
        print(result)
        return 
    flips(result+"H",n-1)
    flips(result+"T",n-1)

flips("",3)
