from critter_bot.models.CombatState import CombatState
from critter_bot.models.DeathState import DeathState
from critter_bot.models.HealingState import HealingState
from critter_bot.models.InteractState import InteractState
from critter_bot.models.NavigationState import NavigationStateInterface

states = [
    DeathState(),      # 1. Handle emergencies first
    CombatState(),     # 2. If fighting, focus on fighting
    HealingState(),    # 3. Heal before starting new fights
    InteractState(),   # 4. If a pet is close, click it
    NavigationStateInterface()  # 5. Otherwise, look for pets
]