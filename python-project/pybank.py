import json
import os


DATA_FILE = 'bank_data.json'

#load user data
def load_data():
    if not os.path.exists(DATA_FILE):
        return {'Account': {}}
    with open(DATA_FILE, 'r') as file:
        return json.load(file)

#save user data
def save_data(data):
    with open(DATA_FILE, 'w') as file:
        json.dump(data, file, indent=4)

 
#create an account
def create_account(data):
   name = input('Enter your name: ')
   pin = input('Enter your Pin: ')

   account_no= str(1000000001 + len(data['Account']))

   data['Account'][account_no] = {
      'name': name,
      'pin': pin,
      'balance': 0.0,
      'transactions':[]
   }

   save_data(data)
   print('Account created Successfully!! Your account number is', account_no)
   
# data = load_data()
# create_account(data)

#login
def login(data):
    account_number = input('Enter account number: ')

    if account_number not in data['Account']:
        print('Account not found')
        return None
    
    pin_number = input('Enter your PIN number: ')

    if pin_number != data['Account'][account_number]['pin']:
        print('Wrong PIN')
        return None
    
    print('Welcome', data['Account'][account_number]['name'])
    return account_number


# data=load_data()
# login(data)


#check balance
def check_balance(data, account_number):
    balance = data['Account'][account_number]['balance']
    print(balance)

# data= load_data()
# user= login()
# if user:
#     check_balance(data, user)

#deposit

def deposit(data, account_number):
    deposit_amount = float(input('Enter Amount: '))

    if deposit_amount <= 0:
        print(f'amount must be greater than:{deposit_amount}')
        return
    
    data['Account'][account_number]['balance'] += deposit_amount
    data['Account'][account_number]['transactions'].append({
        'type':'deposit',
        'amount':deposit_amount
    })
    save_data(data)
    print('Deposit successful! New balance:', data['Account'][account_number]['balance'])


#withdraw
def withdraw(data, account_number):
    withdrawal_amount = float(input('Enter Amount: '))

    if withdrawal_amount <= 0:
        print(f'amount must be greater than:{withdrawal_amount}')
        return

    if withdrawal_amount > data['Account'][account_number]['balance']:
        print('Insufficient funds')
        return
    data['Account'][account_number]['balance'] -= withdrawal_amount
    data['Account'][account_number]['transactions'].append({
            'type':'withdraw',
            'amount':withdrawal_amount
        })
    save_data(data)
    print('Withdrawal successful! New balance:', data['Account'][account_number]['balance'])





#transfer
def transfer(data, account_number):
    recipient_account_number = input('Enter recipient Account Number: ')

    if recipient_account_number not in data['Account']:
        print('recipient account number not found')
        return
    if recipient_account_number == account_number:
        print('You cannot transfer to your own account')
        return

    transfer_amount = float(input('Enter amount: '))

    if transfer_amount <= 0:
        print('invalid ammount')
        return

    if transfer_amount > data['Account'][account_number]['balance']:
        print('insufficient funds')
        return
    data['Account'][account_number]['balance'] -= transfer_amount
    data['Account'][recipient_account_number]['balance'] += transfer_amount

    #record both transaction
    data['Account'][account_number]['transactions'].append({
        'type': 'transfer_out',
        'amount': transfer_amount,
        'to': recipient_account_number
    })
    data['Account'][recipient_account_number]['transactions'].append({
        'type': 'transfer_in',
        'amount': transfer_amount,
        'from': account_number
    })

    save_data(data)
    print('Transfer successful! New balance:', data['Account'][account_number]['balance'])




#show history

def show_history(data, account_number):
    transaction_history = data['Account'][account_number]['transactions']
    if not transaction_history:
        print('no transaction history')

        #print transaction history
    for transaction in transaction_history:
        if transaction['type'] == 'transfer_out':
            print('Transfer out:', transaction['amount'], 'to', transaction['to'])
        elif transaction['type'] == 'transfer_in':
            print('Transfer in:', transaction['amount'], 'from', transaction['from'])
        else:
            print(transaction['type'].capitalize() + ':', transaction['amount'])

#account menu
def account_menu(data, account_number):

    while True:
            print('\n1. Check Balance  2. Deposit  3. Withdraw  4. Transfer  5. Transaction History  6. Logout')
            
            choice = input('Choose an option: ')
            
            if choice == '1':
                check_balance(data, account_number)
            elif choice == '2':
                deposit(data, account_number)
            elif choice == '3':
                withdraw(data, account_number)
            elif choice == '4':
                transfer(data, account_number)
            elif choice == '5':
                show_history(data, account_number)
            elif choice == '6':
                print('Logged out')
                break
            else:
                print('Invalid choice try again')



#main function
def main():
    data = load_data()

    while True:
        print('\n1. Create Account   2. Login   3. Exit')
        choice = input('Choose an option: ')
        if choice == '1':
            create_account(data)
        elif choice == '2':
            user = login(data)
            if user:
                account_menu(data, user) 
        elif choice == '3':
            print('Good bye')
            break
        else: 
            print('Invalid choice, try again')
        
main()
    

   



