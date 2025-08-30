import math 
import numpy as np
def f1(x,y,z):
    return 1
def f2(x,y,z):
    return 2*x
def f3(x,y,z):
    return 2*y 
def f4(x,y,z):
    return 2*z 
def f5(x,y,z):
    return math.exp(x)+y-z
def f6(x,y,z):
    return x
def f7(x,y,z):
    return -x 
def F1(x,y,z):
    return x+y+z-3
def F2(x,y,z):
    return x**2 + y**2 + z**2 -5
def F3(x,y,z):
    return math.exp(x)+x*y-x*z-1
def compute_F(np_array,Xk_array):
    rows,cols=np_array.shape
    A=np.zeros((rows,cols))
    A[0][0]=np_array[0][0](Xk_array[0][0],Xk_array[1][0],Xk_array[2][0])
    A[1][0]=np_array[1][0](Xk_array[0][0],Xk_array[1][0],Xk_array[2][0])
    A[2][0]=np_array[2][0](Xk_array[0][0],Xk_array[1][0],Xk_array[2][0])
    return A 
def compute_F_differentiated_inverse(np_array,Xk_array):
    x=Xk_array[0][0]
    y=Xk_array[1][0]
    z=Xk_array[2][0]
    rows,cols=np_array.shape
    A_differentiated=np.zeros((rows,cols))
    for i in range(rows):
        for j in range(cols):
            A_differentiated[i][j]=np_array[i][j](x,y,z)
    inverse=np.linalg.inv(A_differentiated)
    return inverse 
def matrix_product(np_array1,np_array2):
    return np.dot(np_array1,np_array2)

def check_small_derivative_limit(delta,product):
    rows,cols=product.shape
    for i in range(rows):
        for j in range(cols):
            if(delta[i][j]<abs(product[i][j])):
                return False 
    return True 
def Newton_Raphson_solution(F,F_differentiated,Xo,convergence_limit,n_max):
    for i in range(n_max):
        A=compute_F(F,Xo)
        A_diff=compute_F_differentiated_inverse(F_differentiated,Xo)
        product=matrix_product(A_diff,A)
        if(check_small_derivative_limit(convergence_limit,product)):
            return np.subtract(Xo,product)
        Xo=np.subtract(Xo,product)
    return Xo        
    
    
    
F_differentiated=np.array([[f1,f1,f1],[f2,f3,f4],[f5,f6,f7]],dtype=object)
F=np.array([[F1],[F2],[F3]],dtype=object)
convergence_limit=np.array([[10**-5],[10**-5],[10**-5]])
n_max=100
Xo=np.array([[1],[0],[1]])
print(Newton_Raphson_solution(F,F_differentiated,Xo,convergence_limit,n_max))





