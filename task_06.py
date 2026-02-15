class WrongNumberOfPlayersError(Exception):
    pass

class NoSuchStrategyError(Exception):
    pass

def rps_game_winner(players):
    if len(players) != 2:
        raise WrongNumberOfPlayersError("Должно быть ровно два игрока")
    p1, p2 = players
    name1, move1 = p1
    name2, move2 = p2
    moves = {'R', 'P', 'S'}
    if move1 not in moves or move2 not in moves:
        raise NoSuchStrategyError("Неверный ход. Допустимо: R, P, S")
    if move1 == move2:
        return f"{name1} {move1}"
    win_comb = {('R','S'):1, ('S','P'):1, ('P','R'):1}
    if (move1, move2) in win_comb:
        return f"{name1} {move1}"
    else:
        return f"{name2} {move2}"

try:
    print(rps_game_winner([['player1', 'P'], ['player2', 'S'], ['player3', 'S']]))
except WrongNumberOfPlayersError as e:
    print("WrongNumberOfPlayersError")

try:
    print(rps_game_winner([['player1', 'P'], ['player2', 'A']]))
except NoSuchStrategyError as e:
    print("NoSuchStrategyError")

print(rps_game_winner([['player1', 'P'], ['player2', 'S']]))
print(rps_game_winner([['player1', 'P'], ['player2', 'P']]))