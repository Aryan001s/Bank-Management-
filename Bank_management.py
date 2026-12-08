
# user={}
# def home_page():
#     a=1
#     b=2
#     print('Home Page ')
#     print('Press','1','if you are existing user')
#     print('Press','2','if you are new user')
#     qwq=int(input('Enter the option'))
#     if qwq == 1:
        
#         input("Enter you're name as per youre Account")
#         c=int(input('Enter the Account number last six digit'))
#         if c == 654432 or c == 123456:
#             print('Wellcome')
#             if len(c) != 5 or c.isdigit():
#                 print('Too Shorter or biger than 6 digits')
#             else:
#                 print('Approved')
#         else:
#             print('The Account does not Exist')
            
#         passw=int(input('Enter the Pin'))
#         if(passw == 11111 or passw == 123123):
#             print('The pin Verified successfully')
            
#     elif(qwq == 2):
        
#         new_Name=input('Enter you re name as per Adhar Card')
#         new_userpin=int(input('Enter the pin'))
#         phone_num=int(input('Enter you re Phonenumber'))
#         import random
#         ran_acc=random.randint(875989954,988778767)

        

# def main_menu():
#     print('Enter',101,'for Credit')
#     print('Enter',102,'for Debit')
#     print('Enter',103,'for Change Pin')
#     print('Enter',104,'for Check Balance')
#     print()
#     a=int(input('Enter the Value'))
#     if a == 101:
#         print('Credit')
#         balnce=2030010
#         v=int(input('Enter the money you want to Deposit'))
#         q=v+balnce
#         print('The new balance is ','$',q)

    
    
#     elif(a == 102):
#         print('Debit')
#         print('The Balance is ',q )
#         deb=int(input('Enter the Amount you want to take'))
#         new_bal=q-deb
#         print('The new Balance is ',new_bal)

#         updted_balance=new_bal
        

#     elif(a == 103):
    
      
#         print('Change the pin')
#         pin=int(input('Enter the existing pin'))
#         if pin == 11111:
#             new_pin=int(input('Enter the new pin'))
#             confim_pin=int(input("Re enter the pin"))
#             if new_pin == confim_pin:
#                 print('Pin changed upadted')
#             else:
#                 print('Re enter properly')
#     # not completed



#         elif(a == 104):
#             print('Balance',updted_balance)
       
                
# home_page()
# main_menu()



import random

user = {}

def home_page():
    print('Home Page')
    print('Press 1 if you are an existing user')
    print('Press 2 if you are a new user')

    qwq = int(input('Enter the option: '))

    if qwq == 1:
        name = input("Enter your name as per your account: ")
        c = input('Enter the account number (last six digits): ')

        if c == '654432' or c == '123456':
            print('Welcome')

            if len(c) == 6 and c.isdigit():
                print('Account Approved')

                passw = int(input('Enter the PIN: '))

                if passw == 11111 or passw == 123123:
                    print('The PIN Verified Successfully')
                    main_menu()
                else:
                    print('Incorrect PIN')

            else:
                print('Account number must contain 6 digits')

        else:
            print('The Account does not Exist')

    elif qwq == 2:
        new_Name = input('Enter your name as per Aadhaar Card: ')
        new_userpin = int(input('Enter the PIN: '))
        phone_num = input('Enter your Phone Number: ')

        if len(phone_num) == 10 and phone_num.isdigit():
            ran_acc = random.randint(100000, 999999)

            user[ran_acc] = {
                'name': new_Name,
                'pin': new_userpin,
                'phone': phone_num,
                'balance': 0
            }

            print('Account Created Successfully')
            print('Your Account Number is:', ran_acc)

        else:
            print('Invalid Phone Number')


def main_menu():
    balance = 2030010

    while True:
        print('\nMain Menu')
        print('Enter 101 for Credit')
        print('Enter 102 for Debit')
        print('Enter 103 for Change PIN')
        print('Enter 104 for Check Balance')
        print('Enter 105 for Exit')

        a = int(input('Enter the Value: '))

        if a == 101:
            print('Credit')
            v = int(input('Enter the money you want to Deposit: '))

            balance = balance + v

            print('The new balance is:', balance)

        elif a == 102:
            print('Debit')
            print('The Balance is:', balance)

            deb = int(input('Enter the Amount you want to take: '))

            if deb <= balance and deb > 0:
                balance = balance - deb
                print('The new Balance is:', balance)
            else:
                print('Insufficient Balance or Invalid Amount')

        elif a == 103:
            print('Change the PIN')

            pin = int(input('Enter the existing PIN: '))

            if pin == 11111:
                new_pin = int(input('Enter the new PIN: '))
                confirm_pin = int(input('Re-enter the PIN: '))

                if new_pin == confirm_pin:
                    print('PIN Changed Successfully')
                else:
                    print('PIN does not match')

            else:
                print('Incorrect Existing PIN')

        elif a == 104:
            print('Balance:', balance)

        elif a == 105:
            print('Thank you 🙏')
            break

        else:
            print('Invalid Option')


home_page()
