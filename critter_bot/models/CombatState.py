import numpy as np
import StateInterface

class CombatState(IState):
    def _onIdentify(self, frame: np.ndarray) -> bool:
        return False

    def _onExecute(self, frame: np.ndarray):
        return
