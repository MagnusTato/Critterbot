from abc import ABC, abstractmethod
from typing import final
import numpy as np

class StateInterface(ABC):
    @final
    def handle(self, frame: np.ndarray) -> bool:
        """
        Template Method: Checks identifying logic first.
        Returns True if the state was handled, False otherwise.
        """
        if self._onIdentify(frame):
            self._onExecute(frame)
            return True
        return False

    @abstractmethod
    def _onIdentify(self, frame: np.ndarray) -> bool:
        """Return True if this state's visual triggers are present."""
        pass

    @abstractmethod
    def _onExecute(self, frame: np.ndarray):
        """Perform the inputs (mouse clicks/keys) for this state."""
        pass