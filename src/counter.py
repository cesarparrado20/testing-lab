class TransactionCounter:
    def __init__(self) -> None:
        self.reset()

    def record_success(self) -> None:
        self.successful += 1
        self.total += 1

    def record_failure(self) -> None:
        self.failed += 1
        # self.total += 1

    def reset(self) -> None:
        self.total = self.successful = self.failed = 0
