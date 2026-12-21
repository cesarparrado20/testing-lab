class InvalidRefund(ValueError):
    pass


class Payment:
    def __init__(self, amount: int) -> None:
        if type(amount) is not int or amount <= 0:
            raise ValueError("Pago inválido")
        self.amount = amount
        self.refunded = 0

    @property
    def available(self) -> int:
        return self.amount - self.refunded

    def refund(self, amount: int) -> None:
        if type(amount) is not int or not 0 < amount <= self.available:
            raise InvalidRefund
        self.refunded += amount
