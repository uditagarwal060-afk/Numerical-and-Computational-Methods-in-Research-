import math 
def function(x):
    y=0.463*x 
    return x+math.tan(y) 
def false_position(function,n_max,a,b,convergence):
    fa=function(a)
    fb=function(b) 
    if(fa*fb>0):
        return "Intermediate value theorem not applicable"
    for i in range(n_max):
        c=(a*fb-b*fa)/(fb-fa)
        if(abs(a-c)<=convergence):
            return c 
        fc=function(c)
        print(i,end=" ")
        print(a,end=" ")
        print(b,end=" ")
        print(c,end=" ")
        print(fa,end=" ")
        print(fb,end=" ")
        print(fc,end=" ")
        print(abs(1-c))
        
        
        if(fc*fa>0):
            a=c 
            fa=fc 
        else:
            b=c 
            fb=c 
            
    return c 
n_max=2000
convergence=10**-200 
a=0.005+9*math.pi/(2*0.463) 
b=11**math.pi/(4*0.463) 
print(false_position(function,n_max,a,b,convergence))
