from GoAhead_vuln_tool.main_goahead import main as goAheadTool_start
from OpenCam_RTSP.mainOpenCam import main as openCamTool_start
from files.banners import MAIN_MENU
from files.baseFunctions import clean_screen, error_action

if __name__ == "__main__":
    print(MAIN_MENU)    
    actions = {
        1: goAheadTool_start,
        2: openCamTool_start,

        0: exit
    }
    while True:
        try:
            input_action = int(input("Выбери действие: "))
            needed_action = actions.get(input_action)

            if needed_action:
                clean_screen() if needed_action != exit else None
                needed_action()

        except ValueError:
            error_action("Неправильное значение", 2)

