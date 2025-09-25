def fizz_buzz( ):
    a=input("enter your number")
    if a%3==0 and a%5==0:
        print("fizzbuzz")
    elif a%3==0:
        print("Fizz")
    elif a%5==0:
        print("Buzz")
    else:
        print("invalid input",a)
fizz_buzz( )


def main():
    if __name__=="__main__":
        main( )

        