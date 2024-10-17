

def fight_enemy(stats_hero, stats_enemy):
    score_hero = int(stats_hero["attack"]) * int(stats_hero["health"]) / int(stats_enemy["defense"])
    score_enemy = int(stats_enemy["attack"]) * int(stats_enemy["health"]) / int(stats_hero["defense"])

    if score_hero > score_enemy:
        print("de held heeft gewonnen.")
        #verhaal moet nog veder gaan

    else:
        print("de held heeft verloren.")
        #verhaal moet veder gaan