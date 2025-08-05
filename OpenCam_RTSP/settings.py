from files.banners import get_OPENCAM_SETTINGS_MENU
from files.baseFunctions import error_action
import files.global_settings as global_settings

settings_actions = {
    1: global_settings.set_API,
    2: global_settings.set_country,
    3: global_settings.open_country_list,
    4: global_settings.set_city,
    5: global_settings.set_page,
    6: global_settings.set_timeout,
    7: global_settings.set_choosen_country,

    0: exit
}

def init_settings_openCam_menu():    
    OPENCAM_SETTINGS_MENU = get_OPENCAM_SETTINGS_MENU()
    print(OPENCAM_SETTINGS_MENU)

    try:
        settings_input = int(input("Выбери действие: "))
        needed_action = settings_actions.get(settings_input)

        if needed_action:
            needed_action()

    except ValueError:
        error_action("Неправильное значение", 2)