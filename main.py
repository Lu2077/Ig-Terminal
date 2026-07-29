import os
import sys

# Importamos las funciones principales de tus módulos en src
from src.scraper import fetch_saved_posts
from src.formatter import format_json_to_text

def main():
    print("==================================================")
    print("🧠 BIENVENIDO A TU ENTORNO DE LECTURA SIN DISTRACCIONES")
    print("==================================================")
    
    # 1. Solicitar el usuario
    username = input("[?] Introduce tu usuario de Instagram: ").strip()
    if not username:
        print("[-] Error: El usuario no puede estar vacío.")
        sys.exit(1)
        
    # Definimos las rutas relativas desde la raíz
    raw_json = "data/raw/saved_posts.json"
    readable_txt = "data/readable/mis_lecturas.txt"
    
    # 2. Ejecutar el Scraper (Límite seguro de 15 posts para evitar bloqueos)
    scraper_exitoso = fetch_saved_posts(username, max_posts=15)
    
    if not scraper_exitoso:
        print("\n[-] El proceso se detuvo debido a un error en el scraper.")
        sys.exit(1)
        
    print("\n[+] Extracción finalizada con éxito. Iniciando limpieza de datos...")
    
    # 3. Ejecutar el Formateador
    format_json_to_text(raw_json, readable_txt)
    
    print("\n==================================================")
    print("🎉 ¡TODO LISTO! Tu feed limpio ha sido generado.")
    print("Para leer tus artículos de tecnología sin algoritmos ejecuta:")
    print(f"👉 less {readable_txt}")
    print("==================================================")

if __name__ == "__main__":
    main()

