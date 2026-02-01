from modules.ia_api import JarvisIA

def test_ia_api():
    ia = JarvisIA()
    comando = "Jarvis abre Spotify"
    print(f"Probando interpretación del comando: {comando}")
    respuesta = ia.interpretar(comando)
    if respuesta:
        print(f"Respuesta de la IA: {respuesta}")
    else:
        print("La IA no devolvió una respuesta válida.")

if __name__ == "__main__":
    test_ia_api()