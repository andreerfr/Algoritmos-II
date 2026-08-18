n = 5

def countdown(n): 

    if(n>0):
        print(n)
        n = (n-1)
        countdown(n)
countdown(n)

q  = 3214

def quebrar(q):
    if(q<=5):
            print(q)
            q = (q%10)
            quebrar(q)
quebrar(q)