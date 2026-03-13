# from typing import List


class Player:
    GOAL = 50
    OVER_FIFTY_PENALTY = 25
    MAX_MISSED_IN_ROW = 3
    MISSED = -1

    # __name: str
    # __points_of_each_round: List[int]
    # __points: int
    # __missed_in_row: int


    def __init__(self,name):
        self.__name =  name
        self.__points_of_each_round = []
        self.__points = 0
        self.__missed_in_row = 0

    def get_name(self):
        return self.__name

    def get_points(self):
        return self.__points

    def get_points_of_each_round(self):
        return self.__points_of_each_round

    #fsdfs
    
    def get_number_of_played_rounds_of_player(self):
        return len(self.__points_of_each_round)

    def has_won(self):
        return self.get_points() == 50
    
    def has_lost(self):
        return self.__missed_in_row >= 3
    
    def still_in_game(self):
        return not self.has_lost() and not self.has_won()

    def add_points(self,points):
        if points == 0:
            self.add_missed_shot()
            self.__points_of_each_round.append(Player.MISSED)
        else:
            self.__missed_in_row = 0
            self.__points += points

            if self.__points > 50:
                self.__points = 25

            self.__points_of_each_round.append(self.__points)
    
    def add_missed_shot(self):
        self.__missed_in_row += 1
