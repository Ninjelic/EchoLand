import GameResources.Enemies.EnemiesIndex as EIndex
import random

def adventure():
    enemy_key = random.choice(list(EIndex.Enemies.keys()))
    enemy = EIndex.Enemies[enemy_key]
    return enemy
