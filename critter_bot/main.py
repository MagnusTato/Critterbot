from critter_bot.services import input_service
from models import States

from services import vision_service

def main():
    while True:
        for state in States.states:
            screenshot = vision_service.capture_screen()

            # If a state was handled, break out of the loop
            if state.handle(screenshot): break



if __name__ == "__main__":
    main()