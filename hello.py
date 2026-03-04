def main():
    greet(name)
    greet()     
    calculate(2)
def calculate(n):
    print(n*n)

def greet(to="world"):
    print("Hello,", to)

name = input("What's your name? ")  
print("Thanks for learning python")

main()