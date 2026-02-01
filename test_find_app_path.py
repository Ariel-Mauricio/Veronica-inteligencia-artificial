from modules.app_manager import AppManager

def test_find_app_path():
    app_name = "Spotify"
    app_path = AppManager.find_app_path(app_name)
    if app_path:
        print(f"Ruta encontrada: {app_path}")
    else:
        print("No se encontró la ruta para la aplicación.")

if __name__ == "__main__":
    test_find_app_path()