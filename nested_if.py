'''a=15
b=40
if a<b:
    print("less")
    if b>a:
        print("more")
a=10
b=20
if a<b:
    print("less")
    if a==b:
        print("equal")
    else:
        print("not equal")
a=10
b=20
if a>b:
    print("less")
    if a==b:
        print("equal")
    else:
        print("not equal")
else:
    print("more")
a=4
b=7
if a<b:
    print("less")
    if b<a:
        print("true")
    elif a!=b:
        print("not equal")
    else:
        print("false")
else:
    print("true")
#task-1: voting
age=int(input("enter age: "))
if age>=18:
    print("Eligible for vote")
else:
    print("not eligible")
#task-2: even or edd
x=int(input("Enter num: "))
if x%2==0:
    print("even")
else:
    print("odd")
#task-3: vowels
x='aeiou'
a=input("enter char: ").lower()
if a in x:
    print("vowel")
else:
    print("consonant")
x=int(input("enter year: "))
if x%4==0:
    print("leap year")
else:
    print("Non leap")
#task-4 guest code
name=input("Enter name: ")
if name == "Tejaswi":
    print("Welcome" , name)
else:
    print("Welcome guest")
a=['sita', 'rama', 'ajay', 'hari', 'priya']
name=input("Enter name: ")
if name in a:
    print("welcome", name)
else:
    print("welcome guest")
#task-5: social media login
x=(input("enter username: "))
y=(input("Enter password: "))
if x=="tejaswi123":
    if y=="teja":
        print("success")
    else:
        print("invalid credentials")
else:
    print("invalid username")
x=(input("enter username: "))
y=(input("Enter password: "))
if x=="tejaswi123" and y=="teja":
    print("success")
else:
    print("invalid username")
#bakery task
price=int(input("Enter price: "))
if price==1200:
    print("Redvelvet cake")
elif price==1000:
    print("choco almond cake")
elif price==800:
    print("Butterscotch")
elif price==600:
    print("normal cake")
else:
    print("Cake not available")'''
#pizza task
x=input("Enter pizza name: ")
if x=='bbq':
    print("1000")
elif x=='crispy chicken':
    print("800")
elif x=='paneer pizza':
    print("600")
elif x=='corn pizza':
    print("400")
    

    
