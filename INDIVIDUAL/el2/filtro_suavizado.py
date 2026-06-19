import cv2
import numpy as np

# 1. CARGAR LA IMAGEN DE PRUEBA
archivo_origen = 'entrada_ruido.jpg'
img_bgr = cv2.imread(archivo_origen)

if img_bgr is None:
    print(f"❌ No se pudo encontrar '{archivo_origen}'.")
    exit()

alto, ancho, canales = img_bgr.shape
print(f"Procesando imagen de {ancho}x{alto} píxeles...")

# --- CONFIGURACIÓN DEL FILTRO ---
radio = 1
pasadas = 5  # <--- Cantidad de veces que aplicaremos el filtro para forzar el cambio visual
# --------------------------------

# Hacemos una copia inicial para empezar el ciclo
imagen_actual = img_bgr.copy()

for i in range(pasadas):
    print(f"Aplicando pasada {i+1} de {pasadas}...")
    # Crear matriz vacía para almacenar el resultado de esta pasada
    img_suavizada = np.zeros((alto, ancho, canales), dtype=np.uint8)
    
    # RECORRER LA IMAGEN (Ventana Deslizante 3x3)
    for y in range(radio, alto - radio):
        for x in range(radio, ancho - radio):
            
            # Extraer la ventana de 3x3 de la imagen de la pasada actual
            ventana = imagen_actual[y - radio : y + radio + 1, x - radio : x + radio + 1]
            
            # Calcular el promedio matemático por cada canal (B, G, R)
            promedio_colores = np.mean(ventana, axis=(0, 1))
            
            # Asignar a la imagen de salida
            img_suavizada[y, x] = promedio_colores.astype(np.uint8)
            
    # Tratamiento de bordes rápidos para cada pasada
    img_suavizada[0, :] = imagen_actual[0, :]
    img_suavizada[alto-1, :] = imagen_actual[alto-1, :]
    img_suavizada[:, 0] = imagen_actual[:, 0]
    img_suavizada[:, ancho-1] = imagen_actual[:, ancho-1]
    
    # La imagen suavizada de esta ronda se convierte en la entrada de la siguiente
    imagen_actual = img_suavizada.copy()

# 2. GUARDAR Y COMPARAR EL RESULTADO FINAL
cv2.imwrite('resultado_suavizado.jpg', imagen_actual)
print("✅ ¡Filtro aplicado con éxito! Se ha guardado 'resultado_suavizado.jpg'.")

# Mostrar ventanas comparativas
cv2.imshow('1. Imagen Original (Con Ruido)', img_bgr)
cv2.imshow('2. Imagen Suavizada (Multi-Pasada 3x3)', imagen_actual)

print("Presiona cualquier tecla para cerrar...")
cv2.waitKey(0)
cv2.destroyAllWindows()