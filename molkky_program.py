from molkky_game import MolkkyGame
from player import Player

def main():
    print("Welcome to play Molkky!")
    players = []
    x = 0
    while True:
        #print(f"Enter the name of the {'first' if len(players) == 0 else 'next'} player:")
        print(f"Enter the name of the {'first' if len(players) == 0 and x == 0 else 'next'} player:")
        name = input()
        x += 1
        if not name and len(players) < 2:
            print("You have to enter at least two players.")
            continue

        if not name and len(players) > 1:
            break
            
        players.append(Player(name))
    
    round = 0

    mg = MolkkyGame(players)

    while not mg.has_ended():
        for player in mg.get_players():
            if not player.still_in_game():
                continue

            print(f"{player.get_name()}'s turn.")
            print(f"How many skittles did {player.get_name()} hit?")
            while True:
                

                try:
                    num = int(input())
                    if num <0 or num > 12:
                        print("You entered a wrong number.")
                        print("Enter a number between 0 and 12:")
                    elif num == 1:
                        print("How many points are marked on the skittle?")
                        num = int(input())
                        break
                    else:
                        break
                except ValueError:
                    print("Invalid integer! Enter a number again:")

            player.add_points(num)

            if player.has_lost():
                print(f"{player.get_name()} has missed 3 times in a row.")
                print(f"{player.get_name()} has to leave the game.")
                print("")
                mg.add_player_to_ranking(player)

            elif player.has_won():
                print(f"{player.get_name()} has 50 points.")
                print(f"{player.get_name()} won!")
                print("")
                mg.add_player_to_ranking(player)
            else:
                pass

        if mg.get_number_of_players_still_in_game() < 2:
            mg.end()
            

        mg.add_round()

        print()
        print("The current score:")
        print(mg)
        #print()

    for i,player in enumerate(mg.get_ranking()):
        if i == 0:
            print(f"{player.get_name()} is the winner!")
        else:
            print(f"{player.get_name()} is in the {i+1}. place.")



main()

#if __name__ == "__main__":
#    main()
