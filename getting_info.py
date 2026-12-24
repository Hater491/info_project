import sys, os, platform, socket, time, json
#
def get_system_info():
    info = {
        "ОС": platform.system(),
        "Версия": platform.release(),
        "Процессор": platform.machine(),
        "Модель процессора": platform.processor(),
        "Ядер CPU": os.cpu_count(),
        "Имя компьютера": platform.node(),
        "Пользователь": os.getlogin(),
        "Python версия": sys.version.split()[0],
        "Python реализация": platform.python_implementation(),
        "Путь к Python": sys.executable,
        "Текущая директория": os.getcwd(),
        "Компилятор": platform.python_compiler(),
        "IP устройства": socket.gethostbyname(socket.gethostname()),
        "Время": time.strftime("%d.%m.%Y %H:%M:%S")
    }

    with open("system_info.json", "w", encoding="utf-8") as f:
        json.dump(info, f, ensure_ascii=False, indent=4)


get_system_info()
