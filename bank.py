import sys

if len(sys.argv)==5:
    bank=sys.argv[1]
    holder_name=sys.argv[2]
    branch=sys.argv[3]
    balance=sys.argv[4]
else:
    print("No user input , using default values")
    bank="sbi"
    holder_name="john doe"
    branch="main"
    balance="1000"
    
print("Bank:",bank)
print("Holder Name:",holder_name)  
print("Branch:",branch)
print("Balance:",balance)    
