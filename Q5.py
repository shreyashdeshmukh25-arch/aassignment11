#program to check entered no. is palindrome or not


def chk_plain(num):
    num=str(num)
    return num==num[::-1]
    


def main():
    no=int(input("enter th number :"))
    ret=chk_plain(no)
    if ret==True:
        print("entered number is palindrome")
    else:
        print("entered number is not palindrome")



if __name__=="__main__":
    main()