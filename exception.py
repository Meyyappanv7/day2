try:
    a=int(input("enter a number: " ))
    b=int(input("enter a number: " ))
    print(a+b)
    
except TypeError as e:
    print("type error",e)
except NameError as e:
    print("name error as",e)
except ValueError as e:
    print("value error as",e)
except Exception:
    print("something worng")

finally:
    print("done")
    
    
