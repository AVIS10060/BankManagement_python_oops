import json 
import random
import string 
from pathlib import Path

class Bank:
    database = 'data.json'
    data = []

    try:
        if Path(database).exists():

            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print("no such file exists ")

    except Exception as err:
        print(f"an exception occured as {err}")

    @classmethod
    def __update(cls):
        with open(cls.database,'w') as fs:
            fs.write(json.dumps(Bank.data))

    @classmethod
    def __accountgenerate(cls):
        alpha = random.choices(string.ascii_letters,k=3)
        num = random.choices(string.digits,k=3)
        spchar = random.choices("!@#$%^&*",k=1)
        id = alpha + num + spchar
        random.shuffle(id)
        return "".join(id)




    def Createaccount(self):
        info = {
            "name" : input("tell me your name "),
            "age": int(input("tell your age ")),
            "email" : input("enter your email"),
            "pin" : int(input("tell your pin ")),
            "accountNo" : Bank.__accountgenerate(),
            "balance":0
        }
        if info["age"] <18 or len(str(info['pin'])) !=4:
            print("sorry you cannot create your account")
        else:
            print("account has been created successfully")
            for i in info:
                print(f"{i} : {info[i]}")
            print("Please note down your account")

            Bank.data.append(info)

            Bank.__update()
    
    def depositmoney(self):
        accnumber = int(input("tell your acc number"))
        pin = int(input("tell your pin "))

        userData = [i for i in Bank.data if i['accountNo'] == accnumber and i['pin'] == pin]
        
        if not userData: 
            print("Sorry, account number or PIN not found.")
        else:
            amount = int(input("how much u want to deposit "))

            userData[0]['balance'] += amount

            Bank.__update()
    
    def withdrawmoney(self):
        accnumber = int(input("tell your acc number"))
        pin = int(input("tell your pin "))

        userData = [i for i in Bank.data if i['accountNo'] == accnumber and i['pin'] == pin]
        
        if not userData: 
            print("Sorry, account number or PIN not found.")
        
        
        else:
            amount = int(input("how much u want to withdraw "))

            if userData[0]['balance'] < amount:
                print("sorry you dont have that much money ")

            userData[0]['balance'] -= amount

            Bank.__update()
            print("amount withdrew successfully")

    def showdetails(self):
        accnumber = int(input("tell your acc number"))
        pin = int(input("tell your pin "))

        userData = [i for i in Bank.data if i['accountNo'] == accnumber and i['pin'] == pin]
        
        if not userData: 
            print("Sorry, account number or PIN not found.")
        
        
        else:
            updatefield = input("what you want to update ")
            if(updatefield == 'name'):
                name = input("enter your new name ")
                userData[0]['name'] = name

            if updatefield == 'pin':
                pin = int(input("enter your new pin "))
                userData[0]['pin'] = pin
            
            if updatefield == 'email':
                email = input("enter your new email ")
                userData[0]['email'] = email
        
        Bank.__update()
        print(f"your  {updatefield}  is updated")
                
        


user = Bank()

print("Press 1 for creating an account ")
print("press 2 for depositing the money in the bank ")
print("press 3 for withdrawing the money in the bank ")
print("press 4 for details ")
print("press 5 for updating the details ")
print("press 6 for deleting your account ")





check = int(input("tell your response :"))


if check ==1:
    user.Createaccount()
if check ==2:
    user.depositmoney()
if check ==3:
    user.withdrawmoney()
if check ==4:
    user.showdetails()
if check ==5:
    user.showdetails()