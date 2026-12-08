#compound interest
p=float(input("enter the principal amount:"))
t=float(input("enter the time:"))
r=float(input("enter the rate of interest:"))
ci=p*(1+r/100)**t-p
print("Compound Interest:",ci)

