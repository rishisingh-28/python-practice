print("Welcome to FizzBuzz!")
def FizzBuzz(n):
    if n%3==0 and n%7==0:
        return 'FizzBuzz'
    elif n%3==0:
        return 'Fizz'
    elif n%7==0:
        return 'Buzz'
    elif '3' in str(n):
        return ("Almost Fizz")
    else:
        return n
m=int(input("Enter a number:"))
for i in range(1, m+1):
   FizzBuzz(i)
   print (FizzBuzz(i))