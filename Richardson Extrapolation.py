def function(x):
    return 1/(1+x**2)
def richardson_function(x,h):
    return (function(x+h)-function(x-h))/(2*h)  
def richardson_derivative(n,m,h,x):
    dp=[[0 for _ in range(m+1)]for k in range(n+1)]
    for i in range(n+1):
        dp[i][0]=richardson_function(x,h/(2**i))
        
    for i in range(1,n+1):
        for j in range(1,i+1):
            epsilon=(4**j)-1 
            dp[i][j]=dp[i][j-1]+((dp[i][j-1]-dp[i-1][j-1])/epsilon)
    return dp 
print(richardson_derivative(10,10,0.1,1))
