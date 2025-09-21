def factrial(x):
    '''this is a recusive way to find the factorial'''
    if x == 0 or x == 1:
        return 1
    else:
        return x*factrial(x-1)
print(factrial.__doc__)
print(factrial(5))