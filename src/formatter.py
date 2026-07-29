import json
import os

def format_json_to_text(raw_json_path, output_text_path):
    if not os.path.exists(raw_json_path):
        print(f"[-] Archivo raw no encontrado en: {raw_json_path}")
        return

    print("[+] Formateando publicaciones para una lectura limpia...")
    
    with open(raw_json_path, 'r', encoding='utf-8') as f:
        posts = json.load(f)

    with open(output_text_path, 'w', encoding='utf-8') as out:
        for post in posts:
            out.write("============================================================\n")
            out.write(f"👤 @{post['author']}  |  📅 {post['date']}\n")
            
            # Ajuste de compatibilidad para Playwright: Asegurar construcción limpia de la URL
            shortcode = post['shortcode']
            if not shortcode.startswith('/'):
                url_final = f"https://instagram.com{shortcode}/"
            else:
                url_final = f"https://instagram.com{shortcode}"
                
            out.write(f"🔗 URL: {url_final}\n")
            out.write("============================================================\n\n")
            
            caption = post['caption']
            if caption:
                lines = caption.split('\n')
                clean_lines = [l for l in lines if not l.strip().startswith('#')]
                clean_caption = '\n'.join(clean_lines).strip()
                out.write(clean_caption + "\n\n")
            else:
                out.write("[Publicación sin texto disponible en pantalla]\n\n")
                
            out.write("------------------------------------------------------------\n\n")

    print(f"[+] ¡Listo! Archivo de lectura creado en: {output_text_path}")

if __name__ == "__main__":
    RAW = "data/raw/saved_posts.json"
    READABLE = "data/readable/mis_lecturas.txt"
    format_json_to_text(RAW, READABLE)

