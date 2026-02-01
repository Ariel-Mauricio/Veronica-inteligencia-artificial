from modules.app_manager import AppManager

def test_open_spotify():
    spotify_path = "C:\\Program Files\\Spotify\\Spotify.exe"
    print(f"Intentando abrir Spotify desde: {spotify_path}")
    resultado = AppManager.open_app(spotify_path)
    if resultado:
        print("Spotify se abrió correctamente.")
    else:
        print("No se pudo abrir Spotify.")

if __name__ == "__main__":
    test_open_spotify()