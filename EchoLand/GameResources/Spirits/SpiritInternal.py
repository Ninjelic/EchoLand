import GameResources.Spirits.SpiritIndex as SI

class Spirit:
    def __init__(self, Name, Type, Health, Dmgperlvl, HPperlvl, Moveset):
        self.eqpslot = "spirits"
        self.name = Name
        self.type = Type
        self.health = Health
        self.dmgperlvl = Dmgperlvl
        self.hpperlvl = HPperlvl
        self.moveset = Moveset

    def init_attacks(self):
        self.attacks = []
        for i in range(len(self.moveset)):
            self.attacks.append(SI.Attacks.get(self.moveset[i-1]))
