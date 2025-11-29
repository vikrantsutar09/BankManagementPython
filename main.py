import json
import random
import string
from pathlib import Path


class Bank:
    database = './BANK MANAGEMENT/data.json'
    data = []

    try:
        if Path(database).exists():    
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print("No suc file exists")
    except Exception as err:
        print(f"An exception occured as {err}")
    
    @classmethod
    def __update(cls):
        with open(cls.database, 'w') as fs:
            fs.write(json.dumps(Bank.data))

    @classmethod
    def __accountgenerate(cls):
        alpha = random.choices(string.ascii_letters, k=3)
        num = random.choices(string.digits, k = 3)
        spchar = random.choices("!@#$%&*+", k = 1)
        id = alpha + num + spchar
        random.shuffle(id)
        return "".join(id)



    def Createaccount(self):
        info = {
            "name": input("Tell your name: "),
            "age": int(input("Tell your age: ")),
            "email": input("Tell your email: "),
            "pin": int(input("Tell your pin: ")),
            "accountNo": Bank.__accountgenerate(),
            "balance": 0
        }

        if info['age'] < 18 or len(str(info['pin'])) != 4:
            print("Sorry you cannot create your account")
        else:
            print("Account has been created succesfully")
            for i in info:
                print(f"{i} : {info[i]}")
            print("Please note down your account number")

            Bank.data.append(info)
            Bank.__update()


    def depositmoney(self):
        accnumber = input("Please tell your account number: ")
        pin = int(input("Tell me your pin: "))

        userdata = [i for i in Bank.data if i['accountNo'] == accnumber and i['pin'] == pin]

        if len(userdata) == 0:
            print("Sorry, no matching account found")
            return
        else:
            amount = int(input("How much you want to deposit: "))

            if amount > 10000 or amount < 0:
                    print("Sorry the amount is to much you can deposite below 10000 and above 0")
            else:
                userdata[0]['balance'] += amount
                Bank.__update()
                print("Amount deposited succesfully")

    
    def withdrawmoney(self):
        accnumber = input("Please tell your account number: ")
        pin = int(input("Tell me your pin: "))

        userdata = [i for i in Bank.data if i['accountNo'] == accnumber and i['pin'] == pin]

        if len(userdata) == 0:
            print("Sorry, no matching account found")
            return
        else:
            amount = int(input("How much you want to withdraw: "))

            if userdata[0]['balance'] < amount:
                    print("Sorry you dont have that much money")
            else:
                userdata[0]['balance'] -= amount
                Bank.__update()
                print("Amount withdraw succesfully")

    
    def showdetails(self):
        accnumber = input("Please tell your account number: ")
        pin = int(input("Tell me your pin: "))

        userdata = [i for i in Bank.data if i['accountNo'] == accnumber and i['pin'] == pin]

        print("\nYour information is: \n")
        for i in userdata[0]:
            print(f"{i} : {userdata[0][i]}")


    def updatedetails(self):
        accnumber = input("Please tell your account number: ")
        pin = int(input("Tell me your pin: "))

        userdata = [i for i in Bank.data if i['accountNo'] == accnumber and i['pin'] == pin]

        if userdata == False:
            print("No such user found!")
        else:
            print("You cannot change the age, account number, balance")
            print("Fill the details for change or leave it empty if no change")

            newdata = {
                "name": input("Please enter new name or press enter to skip: "),
                "email": input("Pleae tell your email or press enter to skip: "),
                "pin": input("Please enter a new pin or press enter to skip: ")
            }

            if newdata["name"] == "":
                newdata["name"] = userdata[0]['name']
            if newdata["email"] == "":
                newdata["email"] = userdata[0]['email']
            if newdata["pin"] == "":
                newdata["pin"] = userdata[0]['pin']

            newdata['age'] = userdata[0]['age']
            newdata['accountNo'] = userdata[0]['accountNo']
            newdata['balance'] = userdata[0]['balance']

            if type(newdata['pin']) == str:
                newdata['pin'] = int(newdata['pin'])

            for i in newdata:
                if newdata[i] == userdata[0][i]:
                    continue
                else:
                    userdata[0][i] = newdata[i]

            Bank.__update()
            print("Details are updated successfully")


    def Delete(self):
        accnumber = input("Please tell your account number: ")
        pin = int(input("Tell me your pin: "))

        userdata = [i for i in Bank.data if i['accountNo'] == accnumber and i['pin'] == pin]

        if userdata == False:
            print("Sorry no such data exists")
        else:
            check = input("Press Y if you actually want to delete the account or press N: ")
            if check == 'n' or check == 'N':
                print("bypassed")
            else:
                idex = Bank.data.index(userdata[0])
                Bank.data.pop(idex)
                print("Account deleted successfully")
                Bank.__update()

user = Bank()

print("Press 1 for creating an account")
print("Press 2 for depositing the money in the bank")
print("Press 3 for withdrawing the money")
print("Press 4 for the details")
print("Press 5 for updating the details: ")
print("Press 6 for deleting an account")

check = int(input("Tell your responce: "))

if check == 1:
    user.Createaccount()

if check == 2:
    user.depositmoney()

if check == 3:
    user.withdrawmoney()

if check == 4:
    user.showdetails()


if check == 5:
    user.updatedetails()

if check == 6:
    user.Delete()