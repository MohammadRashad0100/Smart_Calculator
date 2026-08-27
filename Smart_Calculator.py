def extract_numbers_from_text(text):
    l=[]
    for t in text.split(' '):
        for e in t.split(','):
            try:
                l.append(float(e))
            except ValueError:
                pass
    return l
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def multiply(a,b):
    return a*b
def division(a,b):
    return a/b
def hcf(a, b):
    a=int(a)
    b=int(b)
    H=a if a < b else b
    while H>=1:
        if a%H==0 and b%H==0:
            return H
        H-=1
def lcm(a, b):
    a=int(a)
    b=int(b)
    L =a if a > b else b
    while L<=a*b:
        if L%a==0 and L%b==0:
            return L
        L+=1
def sqrt(a):
    return a**0.5
def end():
    print("Thank You for using Smart Calculator")
    input("Press enter key to exit")
    exit()
def sorry():
    print("This instruction is beyond my ability")
operations0={ 
                'CLOSE':end,
                'END':end,
                'TERMINATE':end,
                'EXIT':end,
                'QUIT':end,
                'FINISH':end
            }
operations1={
                'ROOT': sqrt,
                'SQRT': sqrt
}
operations2={
                'PLUS':add,
                'ADD':add,
                'ADDITION':add,
                'SUM':add,
                'MINUS':sub,
                'SUBTRACT':sub,
                'SUBTRACTION':sub,
                'DIFFERENCE':sub,
                'PRODUCT':multiply,
                'MULTIPLY':multiply,
                'MULTIPLICATION':multiply,
                'MULTIPLIED':multiply,
                'DIVIDE':division,
                'DIVISION':division,    
                'LCM':lcm,
                'HCF':hcf
}
def main():
    print("Welcome to the SMART CALCULATOR")
    while True:
        print()
        text=input("Enter some text\n")
        for word in text.split(' '):
            if word.upper() in operations2.keys():
                try:
                    l=extract_numbers_from_text(text)
                    r=operations2[word.upper()](l[0],l[1])
                    print('result is',r)
                except:
                    print("Something is wrong, please retry")
                finally:
                    break
            elif word.upper() in operations0.keys():
                operations0[word.upper()]()
                break   
            elif word.upper() in operations1.keys():
                try:
                    l=extract_numbers_from_text(text)
                    r=operations1[word.upper()](l[0])
                    print('result is',r)
                except(ValueError, IndexError, ZeroDivisionError):
                    print("Something is wrong, please retry")
                finally:
                    break
        else:
            sorry()
if __name__=="__main__":
    main()
    
