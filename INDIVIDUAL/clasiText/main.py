import cv2
import numpy as np

# Lista con los nombres exactos de tus archivos de imagen
imagenes_entrenamiento = {
    "Césped": "cesped_entrenamiento.jpg",
    "Cemento": "cemento_entrenamiento.jpg",
    "Asfalto": "asfalto_entrenamiento.jpg",
    "Tierra": "tierra_entrenamiento.jpg"
}

print("--- EXTRAYENDO FIRMAS DE TEXTURA ---")

# Diccionario para guardar los resultados numéricos de cada una
firmas = {}

for nombre_superficie, archivo in imagenes_entrenamiento.items():
    # 1. Leer la imagen
    img_bgr = cv2.imread(archivo)
    
    if img_bgr is None:
        print(f"❌ Error: No se pudo cargar '{archivo}'. Revisa si el nombre está bien escrito.")
        continue
        
    # 2. Convertir a HSV para separar el color del brillo
    img_hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
    
    # 3. Tomar un cuadro central de 50x50 píxeles para analizar la textura pura
    alto, ancho, _ = img_hsv.shape
    centro_y, centro_x = alto // 2, ancho // 2
    r = 25 # Radio del cuadro (50x50 en total)
    
    cuadro_central = img_hsv[centro_y - r : centro_y + r, centro_x - r : centro_x + r]
    
    # 4. Calcular el COLOR promedio (Canal H: Hue)
    # El tono en OpenCV va de 0 a 180 (ej: verde suele estar entre 35 y 85)
    color_promedio = np.mean(cuadro_central[:, :, 0])
    
    # 5. Calcular la RUGOSIDAD (Desviación estándar del canal V: Value/Brillo)
    # Si los píxeles vecinos varían mucho en brillo, la desviación es alta (textura rugosa)
    # Si el brillo es casi uniforme, la desviación es baja (textura lisa)
    rugosidad = np.std(cuadro_central[:, :, 2])
    
    # Guardar los datos en nuestra biblioteca de firmas
    firmas[nombre_superficie] = {"color": round(color_promedio, 2), "rugosidad": round(rugosidad, 2)}
    
    print(f"✅ {nombre_superficie} analizado con éxito.")

print("\n--- RESULTADOS (TUS FIRMAS MATEMÁTICAS) ---")
print("Copia estos números en un papel o bloc de notas, los usaremos para los 'if':\n")

for superficie, datos in firmas.items():
    print(f"📌 {superficie}:")
    print(f"   -> Color Promedio (Hue): {datos['color']}")
    print(f"   -> Rugosidad (Desviación V): {datos['rugosidad']}")
    print("-" * 35)