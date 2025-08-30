def fx(x):
    return 1+2/x
def fixed_point_iteration(fx,x0,n_max,epsilon):
    for i in range(n_max):
        try:
            next=fx(x0)
        except ZeroDivisionError:
            return "Try chosing a better starting point for the iteration"
        except Exception as e:
            return e 
        d=next-x0 
        if(abs(d)<=epsilon):
            return next 
        x0=next 
        
    return x0 

x0=1
n_max=1000
epsilon=10**-20 
print(fixed_point_iteration(fx,x0,n_max,epsilon))

        