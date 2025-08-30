def function(x):
    return x**10 -1 

def bisection_method(fx,a,b,convergence,n_max):
    fa=fx(a)
    fb=fx(b)
    if(fa*fb>0):
        return "Root doesn't exist in interval [a,b]"
    if(fa==0):
        return a
    if(fb==0):
        return b 
    error=b-a
    for i in range(n_max):
        error=error/2
        if(error<convergence):
            return a+error
        c=a+error
        fc=fx(c)
        print(i,end=" ")
        print(a,end=" ")
        print(b,end=" ")
        print(c,end=" ")
        print(fa,end=" ")
        print(fb,end=" ")
        print(fc,end=" ")
        print(abs(1-c))
        print() 
        if(fc*fa<0):
            b=c
            fb=fc 
        else:
            a=c
            fa=fc
    return c

a=0
b=1.3 
convergence=10**-20 
n_max=10
bisection_method(function,a,b,convergence,n_max)


