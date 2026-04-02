na_me = input("Please enter your name ").lower()  #ask for name and converts to lower case
if na_me.strip()=="":				     # checks the empty or spaces only
    print("there are only spaces")
else:
    name = ' '.join(na_me.split())                                             #coverts a string a single space string
enter=int(input("enter your age in two numbers: "))         #checks the number is less than 100 and print
j=100
for b in range(j):
    if (b==enter):
        print(f"your age to become 100 will be {j-enter}")
        break
else:                                                                                          #anyinvalid character than infinite loop is printed
    while (2>1):
        print("a")
mylist = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', ' ']
finder=name[:21:1]                                                                          #limits the only 21 character
length = len(finder)
list_len = len(mylist)                                                                             #checking length


for g in range(length):                                                               # checking each letter in string with defined list
    for h in range(list_len):
        if finder[g] == mylist[h]:                                                                   # breaks the inner loops
            break
    else:
        print("invalid character found.")
        break

else:

    print(f"All characters are valid welcome {finder}")
