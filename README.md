# PalkiaFlix - Solución de Streaming para Android TV

## Descripción del Proyecto
PalkiaFlix es una solución cliente-servidor de alto rendimiento desarrollada para la plataforma Android TV. La aplicación permite a los usuarios conectarse a un servidor de streaming remoto en red local, consultar un catálogo multimedia estructurado en JSON y reproducir contenido mediante tecnología de streaming adaptativo. Cuenta con una interfaz cinemática interactiva, efectos de enfoque dinámicos y navegación optimizada para controles remotos de Smart TV.

**Equipo de Desarrollo:**
* Luis Eduardo Sosa Avila
* Harold Krishna Pérez Camacho
* José María Canuto Reyes
* José Alessandro López Hernández

## Arquitectura Utilizada
El proyecto implementa una arquitectura Cliente-Servidor con un enfoque en la eficiencia de datos.
* **Servidor (Backend):** Servidor HTTP programado en Python con soporte para Range Requests, permitiendo la reproducción de archivos de video de gran tamaño y el adelantado/atrasado fluido (seeking).
* **Cliente (Frontend):** Aplicación nativa para Android TV bajo el patrón de diseño Repository Pattern. Utiliza un flujo de datos asíncrono para garantizar que la interfaz nunca se bloquee durante las peticiones de red.

## Tecnologías Utilizadas
* **Backend:** Python (Custom RangeHTTPServer), JSON (Estructuración del catálogo).
* **Frontend:**
  * Lenguaje: Kotlin
  * Interfaz Gráfica: Jetpack Compose for TV (Material 3)
  * Peticiones de Red: Retrofit2 y Gson (serialización)
  * Carga de Imágenes: Coil (Carga asíncrona de portadas)
  * Reproductor Multimedia: Media3 ExoPlayer
  * Navegación: Jetpack Navigation Compose con codificación Base64 para transporte seguro de URLs.
  * Concurrencia: Kotlin Coroutines para procesos en segundo plano.

## Cómo ejecutar el servidor

**Nota Importante sobre los Videos:** 
Debido a los límites de tamaño de GitHub (100 MB por archivo), los recursos multimedia de alta calidad se alojan externamente. 
1. Descargue los archivos `.mp4` desde el siguiente enlace seguro: `(https://drive.google.com/drive/folders/1QguhhFDj9FW2oF3FC9cijhu0INmAnmDT)`
2. Coloque los videos descargados dentro de la carpeta `/Videos/` en la raíz de este servidor.
3. Abrir una terminal (Símbolo del sistema o PowerShell) en la carpeta raíz del servidor (`ServidorPalkiaFlix`).
4. Es indispensable ejecutar el script principal para activar el soporte de video: `py main.py`
5. El servidor iniciará en el puerto 3000 y mostrará el mensaje: "Servidor PalkiaFlix con soporte de video en puerto 3000".

## Cómo configurar la dirección del servidor en la aplicación
1. En el proyecto de Android Studio, localizar el archivo `ApiService.kt`.
2. Verificar la variable `BASE_URL`:
   * Emulador: `http://10.0.2.2:3000/`
   * Dispositivo Físico: `http://[IP_DE_TU_PC]:3000/`
3. Asegurarse de que el permiso `android:usesCleartextTraffic="true"` esté activo en el `AndroidManifest.xml` para permitir la conexión local.

## Cómo ejecutar la aplicación
1. Sincronizar el proyecto con los archivos de Gradle.
2. Iniciar un emulador de Android TV (1080p).
3. Instalar y ejecutar la app (botón Run).
4. **Interactividad:** Utilizar el DPAD (flechas) para navegar. Notará que al seleccionar un video, la portada de fondo y la sinopsis cambian dinámicamente y la tarjeta se expande (efecto focus). Presione Enter para iniciar la reproducción.

## Evidencia del Proyecto

### 1. Servidor Funcionando (Python con soporte de Rangos)
![Servidor Running](imagenes/servidor.png) 

### 2. Catálogo Cinemático (Jetpack Compose TV)
![Catalogo PalkiaFlix](imagenes/catalogo.jpg) 

### 3. Reproductor Media3 ExoPlayer en Acción
![Reproduccion Video](imagenes/reproductor.jpg)
