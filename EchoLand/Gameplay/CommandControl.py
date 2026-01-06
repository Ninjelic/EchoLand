import GameResources.Player.PlayerInternal as PI
import Adventure.AdventureInternal as AD
import GameResources.Spirits.SpiritIndex as SI
import GameResources.Spirits.SpiritInternal as SIn

player = PI.Player(input("Set a username: "))
print(f"Welcome to Echoland, {player.name}!\nThis land is filled with many mysteries\nTo start, you must select a spirit to guide you and fight at your side")
player.acquire(SI.Spirits.get(input("Choose a spirit\nAnger Spirit | Soothing Spirit | Dashing Spirit | Boulder Spirit\n")))

command = ""
while command != "exit":
    command = input("> ").lower()
    parts = command.split(" ")

    match parts[0]:
        case "inventory":
            if len(parts) > 1:
                category = parts[1]
                player.open_inv(category)
            else:
                for i in player.inventory:
                    player.open_inv(i)

        case "adventure":
            player.encounter()

        case "equip":
            if len(parts) > 1:
                player.equip()