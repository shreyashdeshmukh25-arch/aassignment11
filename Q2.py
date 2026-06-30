# program which accepts a no. and prints the counts of that no.
 

def number_in_no(num):
    numbers=len(num)
    numbers=int(numbers)
    return numbers

def main():
    no=input("enter th number :")
    ret=number_in_no(no)
    print("the numbers in given number is :",ret)

if __name__=="__main__":
    main()
