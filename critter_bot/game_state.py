class GameState:
    def __init__(self):
        # Battle info
        self.in_battle = False

        # Health as a percentage (0-100)
        self.player_hp = 100
        self.enemy_hp = 100

        # Active critter index (0,1,2)
        self.active_critter = 0

        # Ability cooldowns / readiness
        self.abilities_ready = [True, True, True]

        # Victory / defeat flags
        self.victory_screen = False
        self.defeat_screen = False

    def update_health(self, player_hp_percent, enemy_hp_percent):
        self.player_hp = player_hp_percent
        self.enemy_hp = enemy_hp_percent

    def set_battle_state(self, in_battle):
        self.in_battle = in_battle

    def set_ability_ready(self, index, ready=True):
        self.abilities_ready[index] = ready

    def set_victory(self, won=True):
        self.victory_screen = won
        self.defeat_screen = not won
