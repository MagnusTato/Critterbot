from screen_capture import ScreenCapture
from vision import Vision
from input_controller import InputController
from game_state import GameState
from fsm import FiniteStateMachine, BotState
import regions
import cv2

cap = ScreenCapture()
vision = Vision()
input_ctrl = InputController()
game_state = GameState()
fsm = FiniteStateMachine()

def center(region):
    x, y, w, h = region
    return x + w // 2, y + h // 2

while True:

    # --------------------
    # PERCEPTION (DEBUG)
    # --------------------

    ability1_visible, ability1_score = vision.match_template(
        cap.get_region(*regions.ABILITY_1),
        "templates/ability1.png"
    )

    victory_visible, victory_score = vision.match_template(
        cap.get_region(*regions.VICTORY_SCREEN),
        "templates/victory.png"
    )

    loss_visible, loss_score = vision.match_template(
        cap.get_region(*regions.LOSS_SCREEN),
        "templates/loss.png"
    )

    print("Ability1:", ability1_visible, ability1_score)
    print("Victory:", victory_visible, victory_score)
    print("Loss:", loss_visible, loss_score)

    game_state.in_battle = ability1_visible

    # --------------------
    # FSM TRANSITIONS
    # --------------------

    if fsm.state == BotState.IDLE:
        if game_state.in_battle:
            fsm.set_state(BotState.IN_BATTLE)

    elif fsm.state == BotState.IN_BATTLE:
        if victory_visible or loss_visible or not game_state.in_battle:
            fsm.set_state(BotState.POST_BATTLE)

    elif fsm.state == BotState.POST_BATTLE:
        fsm.set_state(BotState.IDLE)

    # --------------------
    # ACTIONS
    # --------------------

    if fsm.state == BotState.IN_BATTLE:
        input_ctrl.click(*center(regions.ABILITY_1))

    if fsm.state == BotState.POST_BATTLE:
        input_ctrl.click(*center(regions.VICTORY_SCREEN))

    if cv2.waitKey(1) == ord("q"):
        break

cv2.destroyAllWindows()
