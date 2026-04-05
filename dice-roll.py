import random


while True:
    choice=input("Roll the dice ?(Yes/No):")
    if choice=='yes' or choice=="Yes" or choice=="YES" or choice=="YEs" or choice=="YeS":
        d1=random.randint(1,6)
        d2=random.randint(1,6)
        print(f'You rolled a {d1} and a {d2}.')
    elif choice== 'no' or choice=="NO" or choice=="No":
        print("Thanks for Playing!")
        break
    else:
        print("Invalid choice!")

