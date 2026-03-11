#!/usr/bin/env python3
"""Simpson's rule numerical integration — zero deps."""
import math

def simpson(f, a, b, n=100):
    if n%2: n+=1
    h=(b-a)/n; s=f(a)+f(b)
    for i in range(1,n):
        s+=f(a+i*h)*(4 if i%2 else 2)
    return s*h/3

def simpson38(f, a, b, n=99):
    while n%3: n+=1
    h=(b-a)/n; s=f(a)+f(b)
    for i in range(1,n):
        s+=f(a+i*h)*(3 if i%3 else 2)
    return s*3*h/8

def test():
    assert abs(simpson(math.sin, 0, math.pi, 100)-2.0)<1e-10
    assert abs(simpson(lambda x:x**2, 0, 1, 100)-1/3)<1e-10
    assert abs(simpson(math.exp, 0, 1, 100)-(math.e-1))<1e-10
    assert abs(simpson38(math.sin, 0, math.pi, 99)-2.0)<1e-6
    print(f"∫sin(x)dx [0,π] = {simpson(math.sin, 0, math.pi):.10f}")
    print("All tests passed!")
if __name__=="__main__": test()
