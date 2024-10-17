from data import get_json_data


def read_hero_stats(chosen_character_name):
    data_dict = get_json_data("data.json")
    hero_dict = data_dict["characters"]

    for hero in hero_dict:
        if hero["name"] == chosen_character_name:
            return hero["stats"]

def read_enemy_stats(enemy_name):
    data_dict = get_json_data("data.json")
    enemy_dict = data_dict["enemies"]

    for enemy in enemy_dict:
        if enemy["name"] == enemy_name:
            return enemy["stats"]

def fight_enemy(character, enemy):
    stats_hero = read_hero_stats(character)
    stats_enemy = read_enemy_stats(enemy)

    score_hero = int(stats_hero["attack"]) * int(stats_hero["health"]) / int(stats_enemy["defense"])
    score_enemy = int(stats_enemy["attack"]) * int(stats_enemy["health"]) / int(stats_hero["defense"])

    if score_hero > score_enemy:
        print("de held heeft gewonnen.")
        #verhaal moet nog veder gaan

    else:
        print("de held heeft verloren.")
        #verhaal moet veder gaan