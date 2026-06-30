# progggrm which accepts a no. and prints  reverse of it


def reverse_of_no(num):
    rev=num[::-1]
    rev=int(rev)
    return rev
    


def main():
    no=input("enter th number :")
    ret=reverse_of_no(no)
    print("the reverse of numbber is :",ret)

if __name__=="__main__":
    main()