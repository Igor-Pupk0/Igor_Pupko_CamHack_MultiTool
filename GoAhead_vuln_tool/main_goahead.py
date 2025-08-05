### Импорт библиотек
from files.baseFunctions import error_action, clean_screen
import GoAhead_vuln_tool.goAhead_functions as mainfuncs
from GoAhead_vuln_tool.settings import init_settings_goahead_menu, global_settings
from files.banners import GOAHEAD_MENU


def main():
    settings = global_settings.settings
    while True:
        search_request = 'realm="GoAhead"',
        search_request = f'realm="GoAhead" country:"{settings.country}"' if settings.country != "" else 'realm="GoAhead"'

        while True:
            clean_screen()
            print(GOAHEAD_MENU)

            try: action_input = int(input("Выбери действие: "))
            except ValueError:
                error_action("Неправильное значение", 2)
                continue
            
            match action_input:
                case 1:
                    mainfuncs.get_api_results(settings.API_KEY, search_request, settings.page)
                case 2:
                    mainfuncs.ping_ips_for_valid(settings.timeout)
                case 3:
                    mainfuncs.find_vuln_cameras(settings.timeout)
                case 4:
                    mainfuncs.get_creditionals_from_vuln_ips(settings.timeout)
                case 5:
                    mainfuncs.all_in_one(settings.API_KEY, search_request, settings.page, settings.timeout)
                case 0:
                    exit()
                case 99:
                    init_settings_goahead_menu()
