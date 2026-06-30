# program for check the given number is prime or not prime

def chkprime(num):
    zlist=[]
    for i in range(1,11):
       ans=num%i
       zlist.append(ans)
    freq=0
    for ele in zlist:
        if ele==0:
            freq=freq+1
    return freq


def main():
    no=int(input("enter the number to weather it is prime or not : "))
    ret=chkprime(no)
    if no<=10:
        if ret==2:
            print("the entered number is prime number")
        else:    
            print("the entered number is not a prime number")
    elif ret==1:
            print("the entered number is prime number")
    else:
            print("the entered number is not a prime number")
                    
                
            

if __name__=="__main__":
    main()            
