
for i in range(1,10):
    print(i)

i=1
while i<=10:
    print(i)
    i=i+1
    
N=int(input('N= '))
i=1
sum=0
while i<=N:
    sum=sum+i
    i=i+1
    print(sum)
    
# number defining
num=int(input("Enter a number : "))
sum=0
temp=num
while temp > 0:
    digit=temp%10
    sum+=digit**3
    temp//=10
if num==sum:
    print(num,"is an armstrong number")
else:
    print(num,"is not an armstrong number")
    
#pin access
correct_pin="1234"
attempts=0
max_attempts=3
while attempts<max_attempts:
    pin=input('Enter your pin')
    if pin==correct_pin:
        print('Access granted')
        break
    else:
        attempts+=1
        print(f'Wrong pin.Attempts left {max_attempts-attempts}')
if attempts==max_attempts:
    print("card blocked due to too many wrong attempts")
  
i=0
while i<=0:
    print("I WILL RUN FOREVER")


