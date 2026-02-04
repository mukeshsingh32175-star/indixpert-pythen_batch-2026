
def vlaid_email():
     flag=False
     while True:
        email=input("enter your email id: ")
        if not email.endswith("@gmail.com"):
            print("email should contain @gmail.com at last")
            continue
        for i in email:
            if i.isdigit():
                flag=True
                break
        if not flag:
            continue

        return email
             
    #  for i in email:
    #   if i>'a' and i<'z' or i>'A' and i<'Z' or i>0 and i<9 and i =='@'  and i=='.':
    #       flag=1
    #       pass
    #   elif flag ==0:  
    #      print("invlid_email") 
def valid_name():
    name=input("enter student name: ")
    if name [0]> 'a' and name[0] <'z' or  name[0]>'A'and  name [0]<'Z':
        pass
    elif name [0]>0 and  name[0]<9: # and name<3:
        print("invalid name")          
def valid_adress():
    location=input("enter your adress: ")
   
    for i in location:
        if i>'a' and i<'Z' or i<'Z' and i>'a':
            pass
     #elif   location>0 and location<9:
     #   print("invalid address")
    else:
        print("invalid address")


listdata=[]
user=int(input("how many user you want to resister: "))
if user < 1 and user > 5:
       print("wrong_value") 
    
for data in range(user):
   # print("enter he deail of student ",{i+1})
    student = {
        "Emial_id": vlaid_email(),
        "name": valid_name(),
        "address": valid_adress(), 
    }
    listdata.append(student)
    
print("\n--- All Students Details ---")
print(listdata)          