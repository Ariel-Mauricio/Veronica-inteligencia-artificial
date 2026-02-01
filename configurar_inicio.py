"""
Script para configurar el inicio automático de Jarvis con Windows
Ejecutar como administrador si es necesario
"""
import os
import sys
import winreg

def crear_acceso_directo_inicio():
    """Crea un acceso directo en la carpeta de inicio de Windows"""
    import subprocess
    
    # Ruta del script batch
    batch_path = os.path.abspath(os.path.join(os.path.dirname(__file__), 'iniciar_jarvis.bat'))
    
    # Carpeta de inicio de Windows
    startup_folder = os.path.join(os.environ['APPDATA'], 
                                   r'Microsoft\Windows\Start Menu\Programs\Startup')
    
    # Crear acceso directo usando PowerShell
    shortcut_path = os.path.join(startup_folder, 'Jarvis.lnk')
    
    ps_script = f'''
    $WshShell = New-Object -comObject WScript.Shell
    $Shortcut = $WshShell.CreateShortcut("{shortcut_path}")
    $Shortcut.TargetPath = "{batch_path}"
    $Shortcut.WorkingDirectory = "{os.path.dirname(batch_path)}"
    $Shortcut.WindowStyle = 7
    $Shortcut.Description = "Jarvis - Asistente Personal"
    $Shortcut.Save()
    '''
    
    try:
        subprocess.run(['powershell', '-Command', ps_script], check=True)
        print(f"✓ Acceso directo creado en: {shortcut_path}")
        print("  Jarvis se iniciará automáticamente con Windows")
        return True
    except Exception as e:
        print(f"✗ Error creando acceso directo: {e}")
        return False

def eliminar_inicio_automatico():
    """Elimina el inicio automático"""
    startup_folder = os.path.join(os.environ['APPDATA'], 
                                   r'Microsoft\Windows\Start Menu\Programs\Startup')
    shortcut_path = os.path.join(startup_folder, 'Jarvis.lnk')
    
    try:
        if os.path.exists(shortcut_path):
            os.remove(shortcut_path)
            print("✓ Inicio automático eliminado")
        else:
            print("No hay inicio automático configurado")
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

if __name__ == "__main__":
    print("=== Configuración de inicio automático de Jarvis ===\n")
    print("1. Habilitar inicio automático")
    print("2. Deshabilitar inicio automático")
    print("3. Salir")
    
    opcion = input("\nSeleccione una opción: ").strip()
    
    if opcion == "1":
        crear_acceso_directo_inicio()
    elif opcion == "2":
        eliminar_inicio_automatico()
    else:
        print("Saliendo...")
