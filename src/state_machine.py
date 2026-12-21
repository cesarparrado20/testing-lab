from enum import Enum, auto


class State(Enum):
    PENDING = auto()
    PROCESSING = auto()
    SUCCESSFUL = auto()
    FAILED = auto()


class InvalidTransition(ValueError):
    pass


class Deposit:
    def __init__(self) -> None:
        self.state = State.PENDING

    def transition(self, target: State) -> None:
        allowed = {
            State.PENDING: {State.PROCESSING},
            State.PROCESSING: {State.SUCCESSFUL, State.FAILED},
        }
        if target not in allowed.get(self.state, set()):
            raise InvalidTransition
        self.state = target
