import cv2
import numpy as np

# 1. Cargar la imagen que queremos clasificar
archivo_prueba = 'prueba.jpg'
img_bgr = cv2.imread(archivo_prueba)

if img_bgr is None:
    print(f"❌ No se encontró la imagen '{archivo_prueba}'. Pon una imagen con ese nombre para testear.")
    exit()

alto, ancho, _ = img_bgr.shape
print(f"Procesando imagen de {ancho}x{alto} píxeles... Esto puede tardar unos segundos.")

# 2. Convertir a HSV
img_hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)

# 3. Crear matriz vacía para el mapa de resultados (Pintaremos cada píxel)
mapa_resultado = np.zeros((alto, ancho, 3), dtype=np.uint8)

# 4. Configurar el tamaño de la ventana (Bloque de 15x15 píxeles)
tam_ventana = 15
radio = tam_ventana // 2

# 5. VENTANA DESLIZANTE: Recorrer la imagen píxel por píxel
for y in range(radio, alto - radio):
    for x in range(radio, ancho - radio):
        
        # Extraer la submatriz (ventana) de 15x15 a nivel de píxel
        ventana = img_hsv[y - radio : y + radio + 1, x - radio : x + radio + 1]
        
        # Calcular las características matemáticas estables basadas en su vecindario
        color_pixel = np.mean(ventana[:, :, 0])      # Tono (H)
        saturacion_pixel = np.mean(ventana[:, :, 1]) # NUEVO: Saturación promedio (S) - Mide la viveza del color
        brillo_pixel = np.mean(ventana[:, :, 2])     # Brillo promedio (V)
        rugosidad_pixel = np.std(ventana[:, :, 2])   # Desviación del brillo (V)
        
        # 6. CLASIFICADOR OPTIMIZADO POR COLOR VS SUPERFICIES NEUTRAS
        
        # A) LÓGICA CÉSPED: Tono verde activo y color vivo (Saturación alta)
        if 35 <= color_pixel <= 85 and saturacion_pixel > 30:
            mapa_resultado[y, x] = [0, 255, 0] # VERDE
            
        # B) LÓGICA TIERRA REAL: Color café/anaranjado, vivo pero opaco (brillo moderado-bajo)
        elif 5 <= color_pixel <= 28 and saturacion_pixel > 30 and brillo_pixel <= 130:
            mapa_resultado[y, x] = [19, 69, 139] # MARRÓN (Tierra)
            
        # C) LÓGICA ASFALTO: Muy oscuro (brillo bajo) y casi sin color (Saturación baja)
        elif brillo_pixel < 95 and saturacion_pixel < 30:
            mapa_resultado[y, x] = [50, 50, 50] # GRIS OSCURO (Asfalto)
            
        # D) LÓGICA CEMENTO / ADOQUINES: Color lavado (Saturación baja) pero con brillo alto
        # Al ignorar la rugosidad aquí, las juntas negras de los bloques ya no confunden al código.
        elif saturacion_pixel < 30 and brillo_pixel >= 95:
            mapa_resultado[y, x] = [180, 180, 180] # GRIS CLARO (Cemento/Camino)
            
        # E) COMODÍN DE RESPALDO: Para limpiar los horizontes lejanos difuminados por la perspectiva
        else:
            if y < alto * 0.35 and 35 <= color_pixel <= 90:
                mapa_resultado[y, x] = [0, 255, 0] # Forzar verde si está en el fondo
            else:
                mapa_resultado[y, x] = [0, 0, 0] # Negro si es un borde desconocido o ruido

# 7. Guardar el mapa de texturas resultante en el disco (Limpio y sin leyendas invasivas)
cv2.imwrite('resultado_mapa.jpg', mapa_resultado)
print("✅ ¡Procesamiento terminado! Se ha guardado 'resultado_mapa.jpg' en tu carpeta.")