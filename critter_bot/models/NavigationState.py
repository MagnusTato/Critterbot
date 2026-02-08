import numpy as np
import StateInterface

class NavigationStateInterface(StateInterface.StateInterface):
    def _onIdentify(self, frame: np.ndarray) -> bool:
        return True

    def _onExecute(self, frame: np.ndarray):
        return
