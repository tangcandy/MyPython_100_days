a = float(input('a= '))
b = float(input('b= '))
c = float(input('c= '))

if a+b>c and a+c>b and b+c>a:
    perimeter = a+b+c
    print(f'The perimeter is {perimeter}')
    s = perimeter / 2
    area = (s * (s-a)*(s-c))**0.5
    print(f'The area is {area}')
else:
    print('Please enter a valid input')