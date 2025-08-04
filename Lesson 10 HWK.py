#   1      2     4     8     16      32        
# 32     16     8     4        2      1

userint=int(input("Enter a whole number"))
numbers=[]


y=0
x=0



while x<userint:
    x=pow(2,y)
    
    y=y+1
    

power=y-2
multiple=pow(2,power)
remainder=userint
a=1
b=0





for i in range(power,0,-1):
    
    multiple=pow(2,i)
    
    if remainder//multiple==1 or remainder//multiple:
        remainder=remainder-multiple
       
        numbers.append(a)
    else:
       
        numbers.append(b)

print(numbers)
        
        