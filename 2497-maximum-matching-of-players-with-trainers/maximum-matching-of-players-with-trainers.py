class Solution:
    def matchPlayersAndTrainers(self, players: list[int], trainers: list[int]) -> int:
        players.sort()
        trainers.sort()
        i,j=0,0
        summ=0
        while i < len(players) and j < len(trainers):
            if players[i] <= trainers[j]:
                summ+=1
                i+=1
                j+=1
            else:
                j+=1
        return summ