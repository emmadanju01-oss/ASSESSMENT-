from random import choice
print ("Hello user")
print ("choose a formula: ")
print ('a =displacement (s=u*t+1/2*a*t^2)')
print ("b =final velocity (v=u+a*t)")
print ("c =final velocity (v^2=u^2+2*a*s)")
print ("d =potential energy (PE=m*g*h)")
print ('e= kinetic energy (KE=1/2*m*v)')

choice=input("Enter a, b, c, d, or e")

if choice== 'a':
    u = float(input('inital velocity u: '))
    t = float(input('time t: '))
    a =float(input("acceleration a: "))
    s= u*t+ 0.5*a*(t**2)
    print("displacement =", s)

elif choice== "b":
    u =float(input("inital velocity u: "))
    t =float(input("time t: "))
    a=float(input("acceleration a: "))
    v = u + a * t
    print("final dispalcement =",v)

elif choice=="c":
     u =float(input("inital velocity u: "))
     a=float(input("acceleration a: "))
     s=float(input("distance s: "))
     v=1/2**u**2+2*a*s
     print("final displacement =", s)

elif choice== "d":
     m=float(input("mass m: "))
     g=float(input("gravitation due to gravity g: "))
     h=float(input("height h: "))
     PE = m * g * h
     print("potential energy =", PE)

elif choice== "e":
     m=float(input("mass m: "))
     v=float(input("velocity v: "))
     KE = 1/2*m*v
     print("kinetic energy =", KE)

else:print("invalid option, RETRY")
