import json

class Utils:
    def __init__(self, user_id):
        with open('./save_new_account.json', 'r') as rebal:   # rebal --> read_balance
            self.account_balance = json.load(rebal)

        self.user_id = user_id

        self.user_index = next(
            (i for i, user in enumerate(self.account_balance)
            if str(user['id']) == str(self.user_id)),
            None
        )

        if self.user_index is None:
            print('User account not found')
            return

        
    def withdraw_payment(self):
            payment = int(input(
                'How much money do you want? '
                '(Please note that you cannot withdraw more than 300,000\n'
                ' Tomans and less than 50,000 Tomans)'
            ))

            if 50000 <= payment <= 300000:
                print(self.user_index)
                self.account_balance[self.user_index]['balance'] -= payment

                with open('./save_new_account.json', 'w') as w:
                    json.dump(self.account_balance, w, indent=5)
                return 'Transaction accepted. Please receive the payment.'

            else:
                print('The entered number is invalid.')


    def deposit_payment(self):
        deposit = int(input('Enter the amount you want to deposit into your account.'))

        self.account_balance[self.user_index]['balance'] += deposit

        with open('./save_new_account.json','w') as w:
            json.dump(self.account_balance,w,indent=1)

        return'The money has been deposited into your account.'
    
# obj = Utils('')

# obj.withdraw_payment()
# obj.deposit_payment()