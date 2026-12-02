number={1,2,3,4,5}
cube={a:a**3 for a in number}
print(cube)

square={a:a**2 for a in number if a%2==0}
print(square)