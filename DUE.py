import random 

floor_number = 0
floor_type = 'none'
Enemys_Killed = 0
current_floor = 'nil'
Health = 100
gold = 50
enemy_damg = 0
enemy_hp = 0
move1 = 'Hit'
move2 = 'heal'
move3 =  'heavey attack'
shop1 = 'none'
shop2 = 'none'
shop3 = 'none'
damage1 = 1
damage3 = 10

def choose_enemy():
    roll = random.randint(1, 10)
    if roll == 10:
        enemy_name = "demon"
        enemy_health = 25
    elif roll >= 8:
        enemy_name = "golum"
        enemy_health = 50
    elif roll == 7:
        enemy_name = "dragon"
        enemy_health = 100
    else:
        enemy_name = "goblin"
        enemy_health = 10
    return enemy_name, enemy_health


print("dungeon Start")
if random.randrange(1,4) == 3:
    print("you have entered a market")
    current_floor = 'shop floor' 
    if random.randrange(1,3) == 1:
     shop1 = 'blast'
     shop3 = 'hyper Blast'
    elif random.randrange(1,2) == 1:
     shop1 = 'stab'
     shop3 = 'slash'
    else:
     shop1 = 'drain'
     shop3 = 'power Blast'
     
     
    print('below are the items currently being sold')
    print(shop1)
    print(shop3)
    print(f'type 1 for {shop1} otherwise type 2 for {shop3}')
    buy = input('what are you going to buy ')
    if buy == 1:
        move1 = shop1
    elif buy == 2:
        move3 == shop3
    else: 
     print('that is not a option to buy')
 


else:
    print("Prepare for battle")
    current_floor = "battle floor"

if current_floor == "battle floor":
    enemy_name, enemy_hp = choose_enemy()
    print(f"You are fighting a {enemy_name}")
    print("What move would you like to use?")
    print(move1)
    print(move2)
    print(move3)
    while enemy_hp > 0:
        current_move = input("what move ")
        if current_move == "Hit":
            enemy_hp -= damage1
            print(f"delt {damage1} damage")
        elif current_move == "Heal":
            Health += 10
            print("healed 10 hp")
        elif current_move == "Heavey Attack":
            enemy_hp -= damage3
            Health -= 1
            print(f"delt {damage3} damage but you lost 1 hp")
        else:
            enemy_hp -= 10
            print("no move selected, dealing 10 damage to enemy")
        if random.randrange(1,2) == 1:
            Health -= 1
            print("the enemy has attack you")
            print(f"you have {Health} left")
        else:
            enemy_hp += 1
            print("the enemy has healed by 1 hp")
        
        print(f"the enemy has {enemy_hp} hp left")
        
print("you have desened another floor")
print(f"You defeated the {enemy_name}")
if random.randrange(1,4) == 3:
    print("you have entered a market")
    current_floor = 'shop floor'
    if random.randrange(1,3) == 1:
         shop1 = 'blast'
         shop3 = 'hyper Blast'
    elif random.randrange(1,2) == 1:
         shop1 = 'stab'
         shop3 = 'slash'
    else:
         shop1 = 'drain'
         shop3 = 'power Blast'
         
         
    print('below are the items currently being sold')
    print(shop1)
    print(shop3)
    print(f'type 1 for {shop1} otherwise type 2 for {shop3}')
    buy = input('what are you going to buy ')
    if buy == 1:
            move1 = shop1
    elif buy == 2:
            move3 == shop3
    else: 
         print('that is not a option to buy')
     

else:
    print("Prepare for battle")
    current_floor = "battle floor"
if current_floor == "battle floor":
    enemy_name, enemy_hp = choose_enemy()
    print(f"You are fighting a {enemy_name}")
    print("What move would you like to use?")
    print(move1)
    print(move2)
    print(move3)
    while enemy_hp > 0:
        current_move = input("what move ")
        if current_move == "Hit":
            enemy_hp -= 1
            print("delt 1 damage")
        elif current_move == "Heal":
            Health += 10
            print("healed 10 hp")
        elif current_move == "Heavey Attack":
            enemy_hp -= 10
            Health -= 1
            print("delt 10 damage but you lost 1 hp")
        else:
            enemy_hp -= 10
            print("no move selected, dealing 10 damage to enemy")
        if random.randrange(1,2) == 1:
            Health -= 1
            print("the enemy has attack you")
            print(f"you have {Health} left")
        else:
            enemy_hp += 1
            print("the enemy has healed by 1 hp")
        
        print(f"the enemy has {enemy_hp} hp left")

    
    

    

    



    


    





 


