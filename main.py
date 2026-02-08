#input a number
num=int(input("Enter the number: "))
t=num
numLen=0
#illiterate loop
while t>0:
    numLen=numLen+1
    t=t//10
if numLen>=4:
    numLen=int(numLen/2)
    chk=0
    while num>0:
        re = num%10
    if chk==numLen:
        midOne=re
    elif chk==(numLen-1):
        midTwo=re
    num=int(num/10)
    chk=chk+1
prod=midOne*midTwo
print("The product of the middle digits of",num,"is",prod)