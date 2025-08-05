str1 = "All silver tea cups".title()
li = ["All","silver","tea","cups"]
n_list = []
for i in li:
    n_list += [i.capitalize()]
str_a = "-".join(n_list)
str_b = "".join(n_list)
str_c = "-".join(n_list)
print(str_a)
print(str_b)
print(str_c)
print("============================")

#vowel count 
s = input()
c=0
for i in s:
    if i=='a' or i=='e' or i=='i' or i=='o' or i=='u':
        c=c+1
    print(c)
    print("========================")
    
