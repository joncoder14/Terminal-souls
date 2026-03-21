import random

def generate_damage(minimum, maximum):
    return random.randint(minimum, maximum)

def show_status(hero_name, hero_hp, enemy_name, enemy_hp):
    print("\n--- STATUS ---")
    print(hero_name + ":", hero_hp, "HP")
    print(enemy_name + ":", enemy_hp, "HP")

def player_turn(hero_hp, enemy_hp, potions):
    turn = True
    while turn:
        print("\n1. Attack")
        print("2. Heal")
        print("3. Special")

        option = input("Choose: ")

        if option == "1":
            damage = generate_damage(10, 25)
            enemy_hp -= damage
            print("You attack for", damage)
            return hero_hp, enemy_hp, potions

        elif option == "2":
            if potions > 0:
                hero_hp += 20
                potions -= 1
                print("You heal 20 HP")
                return hero_hp, enemy_hp, potions
            else:
                print("No potions left")
                continue

        elif option == "3":
            if random.random() < 0.5:
                damage = generate_damage(30, 50)
                enemy_hp -= damage
                print("Special deals", damage)
            else:
                print("Special failed")
            return hero_hp, enemy_hp, potions

        else:
            print("Invalid option")
            continue

def enemy_turn(hero_hp):
    damage = generate_damage(15, 20)
    hero_hp -= damage
    print("Enemy attacks for", damage)
    return hero_hp

def check_winner(hero_hp, enemy_hp):
    if hero_hp <= 0:
        print("\nYou lost")
        return True
    if enemy_hp <= 0:
        print("\nYou won")
        return True
    return False

def main():
    hero_hp = 100
    enemy_hp = 120
    potions = 3
    game_active = True 

    while game_active:
        show_status("Hero", hero_hp, "Enemy", enemy_hp)

        hero_hp, enemy_hp, potions = player_turn(hero_hp, enemy_hp, potions)

        if check_winner(hero_hp, enemy_hp):
            game_active = False  

        else:
            hero_hp = enemy_turn(hero_hp)

            if check_winner(hero_hp, enemy_hp):
                game_active = False   

main()