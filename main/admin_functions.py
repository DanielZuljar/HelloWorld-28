from data import get_json_data

def check_ending_based_on_choices(chosen_story):
    data = get_json_data()
    list_with_choices = []
    list_with_options = []
    for story in data["story_data"]:
        if story == chosen_story:
            for choices in data["story_data"][f"{chosen_story}"]["choices"]:
                for options in choices["options"]:
                    list_with_options.append(options)

    print(list_with_options)

def main():
    check_ending_based_on_choices("story_1")




if __name__ == '__main__':
    main()