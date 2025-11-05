def hc(nts):
    return 140*nts
def fc(citi):
    if citi=="dxb":
        return 350
    elif citi=="shar":
        return 352
    elif citi=="abu":
        return 354
def crc(days):
    if days>=7:
        return 40*days - 50
    else:
        return 40*days - 20
nts=int(input("enter the number of nights :"))
hoc=hc(nts)
print("your hotail cost is ",hoc)
citi=input("enter your destnation :")
flc=fc(citi)
print("your flight cost is ",flc)
days=int(input("enter the number of days :"))
crcc=crc(days)
print("your car rentl cost is ",crcc)
totl=crcc+flc+hoc
print("your total fair is ",totl)