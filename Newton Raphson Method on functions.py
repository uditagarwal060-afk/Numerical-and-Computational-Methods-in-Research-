def fx(x):
    return x**3+x-2*(x**2)-3
def fx_diff(x):
    return 3*(x**2)+1-4*x
def root_newton(fx,fx_diff,xo,n_max,epsilon):
    for i in range(n_max):
        fa=fx(xo)
        fa_diff=fx_diff(xo)
        try:
            d=fa/fa_diff
        except Exception as e:
            return "Choose better point as due to small value of differentiable overflow occurs"
        if(abs(d)<=epsilon):
            return xo-d
        xo=xo-d 
    return xo 

xo=0
n_max=2000 
epsilon=10**-40
print(root_newton(fx,fx_diff,xo,n_max,epsilon))
