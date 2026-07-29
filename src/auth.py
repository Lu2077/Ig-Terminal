import instaloader
import os
import sys

def login_and_save_session():
    print("==================================================")
    print("🔑 INSTAGRAM TERMINAL - CONFIGURACIÓN DE SESIÓN")
    print("==================================================")
    
    username = input("[?] Introduce tu nombre de usuario de Instagram: ").strip()
    
    if not username:
        print("[-] El usuario no puede estar vacío.")
        sys.exit(1)
        
    loader = instaloader.Instaloader()
    
    try:
        print(f"\n[+] Intentando iniciar sesión para @{username}...")
        print("[!] Si tienes verificación en dos pasos (2FA), se te solicitará el código.")
        
        # El login interactivo maneja de forma segura la contraseña en la terminal
        loader.interactive_login(username)
        
        print("\n[+] Login exitoso. Guardando archivo de sesión en el sistema...")
        
        # Guarda la sesión en ~/.config/instaloader/session-usuario
        loader.save_session_to_file()
        
        print("==================================================")
        print("🎉 ¡Sesión guardada correctamente!")
        print("Ya puedes ejecutar el scraper de forma segura.")
        print("==================================================")
        
    except instaloader.exceptions.BadCredentialsException:
        print("\n[-] Error: Contraseña o usuario incorrectos.")
    except instaloader.exceptions.TwoFactorAuthRequiredException:
        print("\n[-] Error: Se requiere 2FA pero no se pudo procesar de forma interactiva.")
    except Exception as e:
        print(f"\n[-] Ocurrió un error inesperado: {e}")

if __name__ == "__main__":
    login_and_save_session()

