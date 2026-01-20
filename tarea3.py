import os
import shutil

# Ruta base donde se encuentran los logs
base_dir = "logs_prueba"

# Diccionario de extensiones y carpetas destino
destinos = {
    ".log_app_1": os.path.join(base_dir, "APP_1"),
    ".log_app_2": os.path.join(base_dir, "APP_2"),
    ".log_app_3": os.path.join(base_dir, "APP_3"),
}

# Recorrer archivos de la carpeta base
for archivo in os.listdir(base_dir):
    ruta_archivo = os.path.join(base_dir, archivo)

    if os.path.isfile(ruta_archivo):
        for extension, carpeta_destino in destinos.items():
            if archivo.endswith(extension):
                os.makedirs(carpeta_destino, exist_ok=True)
                shutil.move(ruta_archivo, os.path.join(carpeta_destino, archivo))
