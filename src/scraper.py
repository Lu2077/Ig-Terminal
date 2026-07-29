import os
import json
import time
import random
from playwright.sync_api import sync_playwright

# Carpeta local para almacenar cookies y almacenamiento del navegador real
USER_DATA_DIR = os.path.join(os.getcwd(), "config", "browser_session")

def fetch_saved_posts(username, max_posts=15):
    print("==================================================")
    print("🕵️ EXTRACCIÓN MEDIANTE AUTOMATIZACIÓN DE NAVEGADOR")
    print("==================================================")
    
    with sync_playwright() as p:
        # Iniciamos un navegador Chromium real
        # Cambia 'headless=False' a 'True' si no quieres ver la ventana después del primer login
        print("[+] Levantando instancia de Chromium...")
        context = p.chromium.launch_persistent_context(
            user_data_dir=USER_DATA_DIR,
            headless=False,  
            args=["--disable-blink-features=AutomationControlled"] # Oculta que es un bot
        )
        
        page = context.new_page()
        
        # Ajustamos el tamaño de pantalla simulando un monitor común
        page.set_viewport_size({"width": 1280, "height": 800})
        
        print("[+] Navegando a la sección de Guardados de Instagram...")
        page.goto(f"https://instagram.com/{username}/saved/")
        
        # DETECCIÓN DE LOGIN MANDATORIO:
        # Si la URL cambia o detecta los campos de login, detiene el script y te pide loguearte a mano
        if "login" in page.url or page.locator("input[name='username']").is_visible():
            print("\n[⚠️] REQUERIDO: Inicia sesión manualmente en la ventana de Chrome que se abrió.")
            print("[!] Una vez que veas tus publicaciones guardadas en la pantalla, regresa aquí.")
            input("[👉] Presiona ENTER en esta terminal cuando ya hayas iniciado sesión con éxito...")
            
            # Guardamos las cookies de la sesión exitosa
            context.storage_state(path=os.path.join(USER_DATA_DIR, "state.json"))
            print("[+] Sesión del navegador guardada localmente para futuras ejecuciones.")

        print("\n[+] Analizando publicaciones guardadas en pantalla...")
        
        extracted_posts = []
        visited_urls = set()
        
        # Simulación de scroll humano para cargar el feed de guardados
        attempts = 0
        while len(extracted_posts) < max_posts and attempts < 10:
            # Localizar todos los bloques de publicaciones en la cuadrícula de Instagram
            links = page.locator("a[href*='/p/']").all()
            
            for link in links:
                href = link.get_attribute("href")
                if href and href not in visited_urls:
                    visited_urls.add(href)
                    shortcode = href.split("/p/")[1].split("/")[0]
                    
                    # Intentar rescatar el texto alternativo o el caption si es visible en el HTML
                    img_element = link.locator("img")
                    caption_text = ""
                    if img_element.is_visible():
                        caption_text = img_element.get_attribute("alt") or ""
                        # Limpiamos el texto que a veces dice "Foto de @usuario el día..."
                        if "Foto de" in caption_text:
                            caption_text = caption_text.split("puede ser una imagen de")[-1]
                    
                    extracted_posts.append({
                        "id": shortcode,
                        "shortcode": shortcode,
                        "author": "Cuentas_Guardadas",
                        "date": "Cargado vía Web",
                        "caption": caption_text.strip()
                    })
                    
                    print(f" 📥 [{len(extracted_posts)}/{max_posts}] Detectado post: https://instagram.com{shortcode}")
                    
                    if len(extracted_posts) >= max_posts:
                        break
            
            # Scroll suave hacia abajo simulando la rueda del mouse
            page.mouse.wheel(0, 800)
            time.sleep(random.uniform(2.5, 4.5)) # Espera aleatoria para que cargue el contenido dinámico
            attempts += 1

        context.close()

    # Guardar en data/raw/saved_posts.json
    output_path = "data/raw/saved_posts.json"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(extracted_posts, f, ensure_ascii=False, indent=4)
        
    print(f"\n[+] Proceso finalizado. {len(extracted_posts)} enlaces guardados en: {output_path}")
    return True


