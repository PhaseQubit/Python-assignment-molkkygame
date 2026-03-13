from player import Player
# from typing import List

class MolkkyGame:
    # __players: List[Player]
    # __number_of_played_rounds: int
    # __ranking: List[Player]
    # __ended: bool

    def __init__(self,players):
        self.__players = players
        self.__number_of_played_rounds = 0
        self.__ranking = []
        self.__ended = False

    def get_players(self):
        return self.__players
    
    def get_number_of_played_rounds(self):
        return self.__number_of_played_rounds

    def get_ranking(self):
        return self.__ranking
    
    def get_number_of_players_still_in_game(self):
        count = 0
        for player in self.__players:
            if player.still_in_game():
                count += 1
        return count
    
    def has_ended(self):
        return self.__ended
    
    def add_player_to_ranking(self,player):
        # self.__ranking.append(player)
        winners = [player for player in self.__ranking if player.has_won()]
        losers = [player for player in self.__ranking if player.has_lost()]


        if player.has_won():
            winners.append(player)
        else:
            losers = [player] + losers

        self.__ranking = winners+losers
        

    def add_round(self):
        self.__number_of_played_rounds += 1

    def end(self):
        self.__ended = True
        for player in self.__players:
            if player not in self.__ranking:
                self.add_player_to_ranking(player)
    def __str__(self):
        s = "Round |"

        for player in self.__players:
            s+= f" {player.get_name():16}|"

        s+="\n"
        s+= "-"*(len("Round |")+len(self.get_players())*18)+"\n"

        for round in range(self.__number_of_played_rounds):
            token = f"{round+1}."
            s+= f"{token:<6}|"

            for player in self.__players:
                token = ""

                if round < len(player.get_points_of_each_round()):
                    if player.get_points_of_each_round()[round] == Player.MISSED:
                        token = "-"
                    else:
                        token = str(player.get_points_of_each_round()[round])

                else:
                    if player.has_won():
                        token="WON"
                    else:
                        token = "LOST"


                s += f" {token :<16}|"

            s+= "\n"

        s += "\n"

        return s

