from hypothesis import given, strategies as st
from hypothesis.stateful import RuleBasedStateMachine, invariant, rule

from src.counter import TransactionCounter


# region example
def test_one_success() -> None:
    counter = TransactionCounter()
    counter.record_success()
    assert counter.total == 1
# endregion


# region property
@given(st.lists(st.booleans()))
def test_total_matches_history(events: list[bool]) -> None:
    counter = TransactionCounter()
    for success in events:
        if success:
            counter.record_success()
        else:
            counter.record_failure()
    assert counter.total == len(events)
# endregion


class CounterMachine(RuleBasedStateMachine):
    def __init__(self) -> None:
        super().__init__()
        self.counter = TransactionCounter()

    @rule(success=st.booleans())
    def record(self, success: bool) -> None:
        c = self.counter
        before = c.total, c.successful, c.failed
        if success:
            c.record_success()
        else:
            c.record_failure()
        assert c.total == before[0] + 1
        assert c.successful == before[1] + int(success)
        assert c.failed == before[2] + int(not success)

    @rule()
    def reset(self) -> None:
        self.counter.reset()
        assert self.counter.total == self.counter.failed == self.counter.successful == 0

    @invariant()
    def counts_agree(self) -> None:
        c = self.counter
        assert c.total == c.successful + c.failed
        assert min(c.total, c.successful, c.failed) >= 0


TestCounter = CounterMachine.TestCase
