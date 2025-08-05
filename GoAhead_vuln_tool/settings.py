from files.banners import get_GOAHEAD_SETTINGS_MENU
from files.baseFunctions import error_action
import files.global_settings as global_settings

settings_actions = {
    1: global_settings.set_API,
    2: global_settings.set_country,
    3: global_settings.open_country_list,
    4: global_settings.set_page,
    5: global_settings.set_timeout,

    0: exit
}

def init_settings_goahead_menu():
    GOAHEAD_SETTINGS_MENU = get_GOAHEAD_SETTINGS_MENU()
    print(GOAHEAD_SETTINGS_MENU)
    
    try: 
        settings_input = int(input("Выбери действие: "))
        selected_action = settings_actions.get(settings_input)
        if selected_action:
            selected_action()
    except ValueError:
        error_action("Неправильное значение", 2)
        pass
