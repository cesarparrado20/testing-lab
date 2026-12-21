import pytest
from hypothesis import given, strategies as st
from hypothesis.stateful import RuleBasedStateMachine, initialize, invariant, precondition, rule

from src.refunds import InvalidRefund, Payment


def test_partial_then_final_refund() -> None:
    payment = Payment(100)
    payment.refund(40)
    payment.refund(60)
    assert payment.available == 0


@given(st.integers(1), st.integers(max_value=0))
def test_nonpositive_refund_has_no_effect(total: int, invalid: int) -> None:
    payment = Payment(total)
    with pytest.raises(InvalidRefund):
        payment.refund(invalid)
    assert (payment.available, payment.refunded) == (total, 0)


class RefundMachine(RuleBasedStateMachine):
    @initialize(total=st.integers(1, 100_000))
    def pay(self, total: int) -> None:
        self.payment = Payment(total)
        self.total = total
        self.receipts: list[int] = []

    # region refund
    @precondition(lambda self: self.payment.available > 0)
    @rule(data=st.data())
    def refund(self, data: st.DataObject) -> None:
        amount = data.draw(st.integers(1, self.payment.available))
        self.payment.refund(amount)
        self.receipts.append(amount)
    # endregion

    @rule(extra=st.integers(1))
    def exceed_balance(self, extra: int) -> None:
        with pytest.raises(InvalidRefund):
            self.payment.refund(self.payment.available + extra)

    @invariant()
    def receipts_match_balance(self) -> None:
        assert self.payment.amount == self.total
        assert self.payment.refunded == sum(self.receipts) <= self.total
        assert self.payment.available == self.total - sum(self.receipts) >= 0


TestRefunds = RefundMachine.TestCase
