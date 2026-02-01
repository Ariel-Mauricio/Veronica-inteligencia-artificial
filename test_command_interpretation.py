from modules.ia_api import JarvisIA

def test_command_interpretation():
    ia = JarvisIA()
    comando = "Jarvis abre Spotify"
    print(f"Probando interpretación del comando: {comando}")
    respuesta = ia.interpretar(comando)
    print(f"Respuesta de la IA: {respuesta}")

if __name__ == "__main__":
    test_command_interpretation()