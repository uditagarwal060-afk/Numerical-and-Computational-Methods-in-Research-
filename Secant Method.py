def fx(x):
    return x**5+x**3+3 
def secant_method(fx,x0,x1,epsilon,n_max):
    for i in range(n_max):
        fx0=fx(x0)
        fx1=fx(x1)
        if(abs(fx0)>abs(fx1)):
            x0,x1=x1,x0
            fx0,fx1=fx1,fx0
        try:
            d=(x1-x0)/(fx1-fx0)
        except ZeroDivisionError:
            return "Division by zero either due to underflow or due to bad choice of starting points"
        except OverflowError:
            return "Bad choice of starting points leads to overflow in the algorithm"
        d=d*fx1
        if(abs(d)<=epsilon):
            return x1-d 
        x0=x1
        x1=x1-d 
    return x1 

x0=-1
x1=1
n_max=1000
print(secant_method(fx,x0,x1,10**-20,n_max))
