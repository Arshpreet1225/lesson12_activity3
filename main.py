num=int(input("enter a number:"))
temp=num
lenght=0
while temp>0:
    lenght=lenght+1
    temp=int(temp/10)
print("total digit of the number",lenght)
if lenght>=4:
    lenght=int(lenght/2)
    chk=0
    while num>0:
        rem=num%10
        if chk==lenght:
            mid1=rem
        elif chk==(lenght-1):
            mid2=rem
        num=int(num/10)
        chk=chk+1
    product=mid1*mid2
    print(f"product of mid digits {mid1}*{mid2}={product}")
else:
    print("its not a 4 or more then 4 digit number")

        
    