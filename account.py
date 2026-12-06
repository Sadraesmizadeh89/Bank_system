import json

class Account:
    def __init__(self,user_id):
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

    def user_account_balance(self):
        return f'your account balance is equal to :{self.account_balance[self.user_index]['balance']}'

