def function(x):
    return (x**4)-3*(x**3)-3*(x**2)+11*x-6
def function_derivative(x):
    return 4*(x**3)-9*(x**2)-6*x+11

def Newton_Raphson(function,function_derivative,n_max,x0,derivative_limit,error_limit):
    print("i",end=" ") 
    print("xi",end=" ")
    print("shift",end=" ")
    print("xi+1",end=" ") 
    print("error")
    for i in range(n_max):
        
        fx0=function(x0)
        fx0_derivative=function_derivative(x0)
        if(abs(fx0_derivative)<=derivative_limit):
            return "Overflow occurs choose a better point in your calculations"
        error=2*(fx0/fx0_derivative) 
        x0-=error
        print(i,end=" ")
        print(x0+error,end=" ")
        print(error,end=" ")
        print(x0,end=" ")
        print(abs(1-x0))
        if(abs(1-x0)<=0.0005):
            return x0 
        
    return x0 

print(Newton_Raphson(function,function_derivative,101,0,10**-20,10**-20))