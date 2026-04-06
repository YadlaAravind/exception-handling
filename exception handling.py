#exception handling
#try-> instruction from which we are expecting the expections
#except->error is raised in try block it will handle by the this block
#else->optional(no exceptions)
#finally->always it will be print
'''
while True:
    a=int(input("a value"))
    b=int(input("b value"))
    try:
        c=a//b
        print(c)
    except:
        print("exceptin is raised")
    else:
        print("non exceptions")
    finally:
        print("programs end")
            
'''
