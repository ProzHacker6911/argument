def totalcalc(bill,tip):
    total = bill*(1+0.01*tip)
    total = round(total,2)
    print("Please pay: ",total)
totalcalc(90,10)