class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.records = []

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.records.append(("存款", amount, self.balance))
            return f"已存款 {amount} 元，餘額：{self.balance}"
        return "無效金額"

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            self.records.append(("提款", -amount, self.balance))
            return f"已提款 {amount} 元，餘額：{self.balance}"
        return "餘額不足或無效金額"

    def check_balance(self):
        return f"帳戶持有人：{self.owner}，餘額：{self.balance}"

    def show_records(self):
        if not self.records:
            return "尚無交易紀錄"
        return "\n".join(f"{t[0]} {abs(t[1])} 元，餘額：{t[2]}" for t in self.records)


class BankSystem:
    def __init__(self):
        self.accounts = {}

    def create_account(self, owner, initial_balance=0):
        if owner in self.accounts:
            return "帳戶已存在"
        self.accounts[owner] = BankAccount(owner, initial_balance)
        return f"帳戶 {owner} 已建立，初始餘額：{initial_balance}"

    def get_account(self, owner):
        return self.accounts.get(owner, "帳戶不存在")

    def transfer(self, sender, receiver, amount):
        sender_acc = self.get_account(sender)
        receiver_acc = self.get_account(receiver)
        if isinstance(sender_acc, str) or isinstance(receiver_acc, str):
            return "帳戶不存在"
        if sender_acc.balance < amount:
            return "餘額不足"
        sender_acc.withdraw(amount)
        receiver_acc.deposit(amount)
        return f"轉帳成功！{sender} 轉給 {receiver} {amount} 元"


def main():
    bank = BankSystem()
    while True:
        print("[1] 創建帳戶 [2] 登入帳戶 [3] 退出")
        choice = input("選擇操作: ")

        if choice == '1':
            name = input("輸入帳戶名稱: ")
            initial = int(input("輸入初始存款: "))
            print(bank.create_account(name, initial))

        elif choice == '2':
            name = input("輸入帳戶名稱: ")
            account = bank.get_account(name)
            if isinstance(account, str):
                print(account)
                continue

            while True:
                print("\n[1] 存款 [2] 提款 [3] 查餘額 [4] 交易紀錄 [5] 轉帳 [6] 登出")
                action = input("選擇操作: ")
                if action == '1':
                    amount = int(input("輸入存款金額: "))
                    print(account.deposit(amount))
                elif action == '2':
                    amount = int(input("輸入提款金額: "))
                    print(account.withdraw(amount))
                elif action == '3':
                    print(account.check_balance())
                elif action == '4':
                    print(account.show_records())
                elif action == '5':
                    receiver = input("輸入收款人名稱: ")
                    amount = int(input("輸入轉帳金額: "))
                    print(bank.transfer(name, receiver, amount))
                elif action == '6':
                    break
                else:
                    print("無效選擇")
        elif choice == '3':
            print("系統退出")
            break
        else:
            print("無效選擇")


if __name__ == "__main__":
    main()
