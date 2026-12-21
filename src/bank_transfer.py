class InsufficientFunds(ValueError):
    pass


def validate_amount(amount: int) -> None:
    if type(amount) is not int or amount <= 0:
        raise ValueError("Se requieren centavos enteros positivos")


class BankAccount:
    def __init__(self, balance: int = 0) -> None:
        if type(balance) is not int or balance < 0:
            raise ValueError("Saldo inicial inválido")
        self.balance = balance

    def deposit(self, amount: int) -> None:
        validate_amount(amount)
        self.balance += amount

    def withdraw(self, amount: int) -> None:
        validate_amount(amount)
        if amount > self.balance:
            raise InsufficientFunds
        self.balance -= amount

    def transfer(self, target: "BankAccount", amount: int) -> None:
        if target is self or not isinstance(target, BankAccount):
            raise ValueError("Cuenta de destino inválida")
        self.withdraw(amount)
        target.deposit(amount)
