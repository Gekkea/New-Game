import random

class BattleSystem:
    def __init__(self):
        self.active = False
        self.enemy = None
        self.log = []

    def start(self, enemy_data):
        self.active = True
        self.enemy = enemy_data.copy()
        self.log = [f"{self.enemy['name']} ortaya çıktı!"]

    def player_attack(self, state):
        if not self.active:
            return None

        dmg = random.randint(1, 4)
        self.enemy["hp"] -= dmg
        self.log.append(f"Sen {dmg} hasar verdin!")

        if self.enemy["hp"] <= 0:
            self.log.append(f"{self.enemy['name']} yenildi!")
            self.active = False
            return "win"

        edmg = random.randint(1, self.enemy.get("attack", 2))
        state["stats"]["hp"] -= edmg
        if state["stats"]["hp"] < 0:
            state["stats"]["hp"] = 0

        self.log.append(f"{self.enemy['name']} sana {edmg} hasar verdi!")

        if state["stats"]["hp"] <= 0:
            self.log.append("Yere yığıldın...")
            self.active = False
            return "lose"

        return "continue"

    def run_away(self):
        self.active = False
        return "escape"