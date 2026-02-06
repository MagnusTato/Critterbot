from enum import Enum

class BotState(Enum):
    IDLE = 0
    IN_BATTLE = 1
    POST_BATTLE = 2


class FiniteStateMachine:
    def __init__(self):
        self.state = BotState.IDLE

    def set_state(self, new_state):
        if new_state != self.state:
            print(f"FSM: {self.state.name} -> {new_state.name}")
            self.state = new_state
