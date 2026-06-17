import subprocess


def move_column_right():
    """Закрывает текущее активное (сфокусированное) окно в Niri."""
    try:
        subprocess.run(["niri", "msg", "action", "focus-column-right"], check=True)
        print("Команда на закрытие активного окна отправлена.")
    except subprocess.CalledProcessError as e:
        print(f"Не удалось закрыть окно: {e}")
    except FileNotFoundError:
        print("Команда 'niri' не найдена.")

def move_column_left():
    try:
        subprocess.run(["niri", "msg", "action", "focus-column-left"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Не удалось: {e}")
    except FileNotFoundError:
        print("Команда 'niri' не найдена.")

def fullscreen():
    """фул скрин лол(как неочевидно)"""
    try:
        subprocess.run(["niri", "msg", "action", "fullscreen-window"], check=True)
        print("Фулскрин!")
    except subprocess.CalledProcessError as e:
        print(f"Не удалось: {e}")
    except FileNotFoundError:
        print("Команда 'niri' не найдена.")