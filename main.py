# Bank Account 
# Deposite money
# withdraw money
# Details
# Updete Details
# Delete accounts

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
            print("No Such file exist")

    except Exception as err:
        print(f"An Exception Occured as {err}")

    @classmethod
    def __update(cls):
        with open(cls.database,'w')as fs:
            fs.write(json.dumps(Bank.data))

    @classmethod
    def __accountgenrate(cls):
        alpha = random.choices(string.ascii_letters,k=3)
        num = random.choices(string.digits,k=3)
        spchar = random.choices("!@#$%^&*", k=1)
        id = alpha + num + spchar
        random.shuffle(id)
        return "".join(id)





    
    def createaccount(self):
        info = {
            "name": input("Tell you name :-"),
            "age": int(input("tell your age :-")),
            "email": input("Tell your email :-"),
            "pin": int(input("tell your 4 number pin :-")),
            "accountNo." : Bank.__accountgenrate(),
            "Balance": 0
        }

        if info['age'] < 18 or len(str(info['pin'])) != 4:
            print("sorry you cannot create your account")
        else:
            print("Account has been created successfully")
            for i in info:
                print(f"{i} : {info[i]}")
            print("please not down your account number")


            Bank.data.append(info)


            Bank.__update()

    def depositemoney(self):
        accnumber = input("please tell your account number")
        pin = int(input("please tell me your pin number"))


        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]


        if userdata == False:
            print("sorry no data found")

        else:
            amount = int(input("How much you want to dposite"))
            if amount > 10000 or amount < 0:
                print("sorry the amount is too much you can deposite below 10000")
                print(userdata)

            else:
                print(userdata)
                userdata[0]['Balance'] += amount
                Bank.__update()
                print("Money deposite successfully")

    def withdrawmoney(self):
        accnumber = input("please tell your account number")
        pin = int(input("please tell me your pin number"))


        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]


        if userdata == False:
            print("sorry no data found")

        else:
            amount = int(input("How much you want to witdraw"))
            if userdata[0]['Balance'] < amount:
                print("sorry you dont have that much money")
                print(userdata)

            else:
                print(userdata)
                userdata[0]['Balance'] -= amount
                Bank.__update()
                print("Money witthdrew successfully")

    def showdetails(self):
        accnumber = input("please tell your account number")
        pin = int(input("please tell me your pin number"))
        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]
        print("your information are \n\n\n")
        for i in userdata[0]:
            print(f"{i} : {userdata[0][i]}")

    def updatedetails(self):
        accnumber = input("please tell your account number")
        pin = int(input("tell your pin number"))

        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]

        if userdata == False:
            print("No such userfound")

        else: 
            print("You can not change the age, account number, balance")
            print("Fill the details for change or leave it empty if no change ")

            newdata = {
                "name":input("please tell new name or press enter :"),
                "email" : input("please tell new email or press enter the email to skip"),
                "pin": input("enter the new pin or press enter to skip")

            }

            if newdata["name"] == "":
                newdata["name"] = userdata[0]['name']
            if newdata["email"] == "":
                newdata["email"] = userdata[0]['email']
            if newdata["pin"] == "":
                newdata["pin"] = userdata[0]['pin']

            newdata['age'] = userdata[0]['age']
            newdata['accountNo.'] = userdata[0]['accountNo.']
            newdata['Balance'] = userdata[0]['Balance']

            if type(newdata['pin']) == str:
                newdata['pin'] = int(newdata['pin'])

            for i in newdata:
                if newdata[i] == userdata[0][i]:
                    continue
                else:
                    userdata[0][i] = newdata[i]


            Bank.__update()
            print("details updated succesfully")

    def deleteaccount(self):
        accnumber = input("please tell your account number")
        pin = int(input("tell your pin number"))
        
        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]

        if userdata ==False:
            print("sorry no such data exist")
        else:
            check = input("press y if you actually want to delete the account or enter")

            if check == 'n' or check == 'N':
                print("bypassed")
            else:
                index = Bank.data.index(userdata[0])
                Bank.data.pop(index)
                print("Account deleted successfully")
                Bank.__update()



            










user = Bank()
print("press 1 for creating an account ")
print("press 2 for Deposting the money in the bank ")
print("press 3 for withddraw the money")
print("press 4 for details")
print("press 5 for updating the details")
print("Press 6 for  deleting the your account")

check  = int(input("Tell your response: - "))

if check == 1:
    user.createaccount()

if check == 2:
    user.depositemoney()

if check == 3:
    user.withdrawmoney()

if check == 4:
    user.showdetails()

if check == 5:
    user.updatedetails()

if check == 6:
    user.deleteaccount()
