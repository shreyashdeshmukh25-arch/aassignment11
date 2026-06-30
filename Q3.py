# program to accept a no. and print a sum of its digits

def sum_of_digits(num):
    sum=0
    for i in num:
        i=int(i)
        sum=sum+i
    return sum    


def main():
    no=input("enter th number :")
    ret=sum_of_digits(no)
    print("the sum of digits are :",ret)

if __name__=="__main__":
    main()