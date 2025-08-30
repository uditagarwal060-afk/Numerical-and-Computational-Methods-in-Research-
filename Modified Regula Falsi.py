import math 
def func(x):
    return x**3-2*math.sin(x)

def modified_regula_falsi(func,a,b,n_max,epsilon):
    fa=func(a)
    fb=func(b)
    if(fa*fb>0):
        return "Root cannot lie in [a,b]"
    if(fa==0):
        return a 
    if(fb==0):
        return b 
    for i in range(n_max):
        if(b-a<epsilon):
            return (a*fb-b*fa)/(fb-fa)
        
        c=(a*fb-b*fa)/(fb-fa)
        fc=func(c)
        if(fa*fc<0):
            fa=fa/2
            b=c
            fb=fc 
        elif(fa*fc>0):
            fb=fb/2
            a=c
            fa=fc 
        else:
            return c 
        
    return a 

print(modified_regula_falsi(func,0.5,2,24,10**-9))    
        