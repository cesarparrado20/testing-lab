"""Un reintento del mismo evento serverless conserva el identificador del pago."""

from uuid import UUID


class ConflictingPayment(ValueError):
    pass


class PaymentProcessor:
    def __init__(self) -> None:
        self.payments: dict[UUID, int] = {}
        self.charged = 0

    def process(self, transaction_id: UUID, amount: int) -> bool:
        if type(amount) is not int or amount <= 0:
            raise ValueError("Importe inválido")
        if transaction_id in self.payments:
            if self.payments[transaction_id] != amount:
                raise ConflictingPayment
            return False
        self.payments[transaction_id] = amount
        self.charged += amount
        return True
