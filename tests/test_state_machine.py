import pytest
from hypothesis import given, strategies as st
from hypothesis.stateful import RuleBasedStateMachine, invariant, precondition, rule

from src.state_machine import Deposit, InvalidTransition, State


def test_cannot_skip_processing() -> None:
    deposit = Deposit()
    with pytest.raises(InvalidTransition):
        deposit.transition(State.SUCCESSFUL)
    assert deposit.state == State.PENDING


terminals = (State.SUCCESSFUL, State.FAILED)


@given(st.sampled_from(terminals), st.sampled_from(State))
def test_terminal_is_final(end: State, target: State) -> None:
    deposit = Deposit()
    deposit.transition(State.PROCESSING)
    deposit.transition(end)
    with pytest.raises(InvalidTransition):
        deposit.transition(target)
    assert deposit.state == end


class DepositMachine(RuleBasedStateMachine):
    def __init__(self) -> None:
        super().__init__()
        self.deposit = Deposit()
        self.expected = State.PENDING

    # region rules
    @precondition(lambda self: self.expected == State.PENDING)
    @rule()
    def start(self) -> None:
        self.deposit.transition(State.PROCESSING)
        self.expected = State.PROCESSING

    @invariant()
    def matches_model(self) -> None:
        assert self.deposit.state == self.expected
    # endregion

    @precondition(lambda self: self.expected == State.PROCESSING)
    @rule(end=st.sampled_from(terminals))
    def finish(self, end: State) -> None:
        self.deposit.transition(end)
        self.expected = end

    @rule(candidate=st.sampled_from(State))
    def try_invalid(self, candidate: State) -> None:
        target = candidate
        if self.expected == State.PENDING and target == State.PROCESSING:
            return
        if self.expected == State.PROCESSING and target in terminals:
            return
        with pytest.raises(InvalidTransition):
            self.deposit.transition(target)


TestDeposit = DepositMachine.TestCase
