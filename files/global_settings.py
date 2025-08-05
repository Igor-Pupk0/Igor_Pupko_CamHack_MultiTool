### Импорт библиотек
import os, json
from files.baseFunctions import error_action

SETTINGS_FILE = "files/settings.json" # Путь к файлу с настройками
SETTINGS_FILE_SOURCE = "files/settings_example.json" # Путь к шаблону с настройками

class Settings:
    def __init__(self): # открывает файл с настройками и достает данные
        try:
            js = open(SETTINGS_FILE, "r", encoding="utf-8") # Получение данных с настроек

        except FileNotFoundError:
            settings_source = open(SETTINGS_FILE_SOURCE, "r", encoding="utf-8")
            with open(SETTINGS_FILE, "w", encoding="utf-8") as file: # Создание файла настроек из шаблона
                file.write(settings_source.read())
            js = open(SETTINGS_FILE, "r", encoding="utf-8")

        self.json_settings = json.loads(js.read())
        js.close()
        self.reload_settings()

    def reload_settings(self):
        self.API_KEY = self.json_settings["settings"]["shodan_API_key"]
        self.page = self.json_settings["settings"]["page"]
        self.timeout = self.json_settings["settings"]["timeout"]
        self.country = self.json_settings["settings"]["country"]
        self.city = self.json_settings["settings"]["city"]
        self.choosen_country = self.json_settings["settings"]["sample_country"]

    def write_settings(self):
        self.json_settings["settings"]["shodan_API_key"] = self.API_KEY
        self.json_settings["settings"]["page"] = self.page
        self.json_settings["settings"]["timeout"] = self.timeout
        self.json_settings["settings"]["country"] = self.country
        self.json_settings["settings"]["city"] = self.city
        self.json_settings["settings"]["sample_country"] = self.choosen_country

        file = open(SETTINGS_FILE, "w")
        json.dump(self.json_settings, file)
        file.close()
        
settings = Settings()

country_codes = [" " ,"AU","MG","AT","MW","AZ","MY","AL","ML","DZ","UM","AI","MV","AO",
            "AD","MP","AQ","MA","AG","MQ","AN","MH","MO","MX","AR","FM","AM","MZ","AW",
            "MD","AF","MC","BS","MN","BD","MS","BB","MM","BH","NA","BZ","NR","BY","NP",
            "BE","NE","BJ","NG","BM","NL","BG","NI","BO","NU","BW","NZ","BR","NC","IO",
            "NO","BN","NF","BV","AE","BF","OM","BI","CK","BT","MI","VU","IM","VA","CX",
            "GB","SH","HU","WK","VE","PK","VI","PW","VG","PA","AS","PG","TP","PY","VN",
            "PE","GA","PN","HT","PL","GY","PT","GM","PR","GH","NT","GP","RE","GT","RU",
            "GF","RW","GN","RO","GW","SV","DE","SM","GI","ST","HN","SA","GD","SZ","GL",
            "SC","GR","PM","GE","SN","GU","VC","DK","KN","DJ","LC","JT","SG","DM","SY",
            "DO","SK","EG","SB","ZR","SO","ZM","SD","EH","SR","WS","SL","ZW","US","IL",
            "HK","IN","TJ","ID","TH","JO","TW","IQ","TZ","IR","TC","IE","TG","IS","TK",
            "ES","TO","IT","tt","YE","TV","CV","TN","KZ","TM","KY","tr","KH","UG","CM",
            "UZ","CA","UA","QA","WF","KE","UY","CY","FO","KI","FJ","CN","PH","CC","FI",
            "CO","FK","KM","FR","CG","PF","KP","TF","KR","HM","CR","CF","CI","td","CU",
            "CZ","KW","CL","KG","CH","LA","SE","LV","SJ","LT","LK","LS","EC","LR","GQ",
            "LB","EE","LY","ET","LI","YU","LU","ZA","MU","JM","MR","JP","MT", ""] # Коды разлиных стран

### Базовые функции настройки

def open_country_list():
    if os.name == 'nt':
        print("Не забудь закрыть блокнот!")
        os.system("notepad files/countries_codes.txt")
    else:
        posix_editor = os.getenv("EDITOR")
        if posix_editor != None:
            os.system(f"{posix_editor} files/countries_codes.txt")
        else:
            error_action("Не удалось открыть файл с кодами стран, может у тебя не установлен EDITOR в переменной окружения?", 7)

def set_country():
    input_country = input("Введи двухзначный код страны (Пример: Польша - PL, США - US): ")

    if input_country.upper() in country_codes:
        settings.country = input_country.upper()
        settings.write_settings()

    else:
        error_action("Такой страны нет", 2)

def set_timeout():
    try: settings.timeout = int(input("Введи сколько секунд будет выделяться на ожидание ответа от хоста: "))
    except ValueError:
        error_action("Неправильное значение", 2)
        
    settings.write_settings()

def set_API():
    settings.API_KEY = input("Введите API ключ от аккаунта на Shodan, правильность ключа на твоей же совести: ")
    settings.write_settings()

def set_page():
    try: settings.page = int(input("Введи номер страницы (если такой страницы не будет то результата не буде): "))
    except ValueError:
        error_action("Неправильное значение", 2)
            
    settings.write_settings()

def set_city():
    city = input("Введи город (на английском, пример: Moscow, Baranovichi): ")
    settings.city = city.capitalize()
    settings.write_settings()

def set_choosen_country():
    input_answer = input("Делать выборку по городу или по стране? (Г - городу, С - стране): ")
    if input_answer.upper() == "Г":
        settings.choosen_country = "False"
        settings.write_settings()

    elif input_answer.upper() == "С" or input_answer.upper() == "C":
        settings.choosen_country = "True"
        settings.write_settings()

    else:
        error_action("Неправильно!", 2)
    

