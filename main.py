import random
n=random.randint(1,100)
c=0

def show():
    x=int(input("Guess the number (1 to 100): "))
    if(x<1 or x>100):
        print("Invalid number!")
        return False
    else:
        if(x==n):
            print(f"Congrats you've guessed correctly in {c} attempts.")
            return True
        elif(x>n):
            print("Lower number please.")
        elif(x<n):
            print("Higher number please.")
        else:
            print("Something went wrong!")
    return False

while True:
    c+=1
    if show():
        break
