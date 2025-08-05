from files.baseFunctions import error_action, clean_screen
import OpenCam_RTSP.openCam_functions as mainfuncs
from OpenCam_RTSP.settings import init_settings_openCam_menu, global_settings
from files.banners import OPENCAM_MENU


def main():
    while True:
        settings = global_settings.settings
        country = settings.country
        city = settings.city
        search_request_country = f'"has_screenshot:True RTSP/1.0 200 OK" country:"{country if country != "" else "has_screenshot:True 'RTSP/1.0 200 OK'"}"'
        search_request_city = f'has_screenshot:True "RTSP/1.0 200 OK" city:"{city if city != "" else "has_screenshot:True 'RTSP/1.0 200 OK' "}"'

        clean_screen()
        print(OPENCAM_MENU)

        try: action_input = int(input("Выбери действие: "))
        except ValueError:
            error_action("Неправильное значение", 2)
            continue

        match action_input:
            case 1:
                if global_settings.settings.choosen_country == "False":
                    print(search_request_city)
                    mainfuncs.get_api_results(settings.API_KEY, search_request_city, settings.page)
                else:
                    print(search_request_country)
                    mainfuncs.get_api_results(settings.API_KEY, search_request_country, settings.page)

            case 2:
                mainfuncs.ping_ips_for_valid(settings.timeout)

            case 3:
                mainfuncs.check_open_camera(settings.timeout)

            case 4:
                mainfuncs.json_to_txt()

            case 5:
                if settings.choosen_country == "False":
                    mainfuncs.all_in_one(settings.API_KEY, search_request_city, settings.page, settings.timeout)
                else:
                    mainfuncs.all_in_one(settings.API_KEY, search_request_country, settings.page, settings.timeout)

            case 99:
                init_settings_openCam_menu()

            case 0:
                exit()
