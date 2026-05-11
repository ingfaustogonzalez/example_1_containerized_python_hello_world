# Proyecto con Podman + Python: Hola Mundo con Logs

[English 🇬🇧](README.md) | [Français 🇫🇷](README-FR.md)

Este proyecto demuestra cómo ejecutar una aplicación Python dentro de contenedores usando Podman y podman-compose, con salidas por:

1. La consola del contenedor.
2. Archivo compartido (log.txt).
3. Respuesta HTTP.

---

# ▶️ Cómo ejecutar el proyecto

## 1. Inicializar la Máquina de Podman (solo primera vez)

En la cónsola, ir a la carpeta donde está almacenada la siguiente carpeta:

```bash
example_1_containerized_python_hello_world
```

luego,

```bash
cd example_1_containerized_python_hello_world
podman machine init   # Si aún no hay ninguna máquina creada
```

## 2. Iniciar la Máquina Virtual

```bash
podman machine start
```

## 3. Levantar los Contenedores del Proyecto

```bash
podman-compose up
```

# 🌐 Acceso a la Aplicación

Una vez que el contenedor esté corriendo, abre el navegador web y accede a:

```bash
http://127.0.0.1:8000
```

o también:

```bash
http://localhost:8000
```

# 🛑 Detener el Proyecto

Para detener los contenedores:

```bash
Ctrl + C
```

# Capturas de Pantalla

## Salida 1: Consola del Contenedor

![Consola del Contenedor](assets/Screenshot_Output_1_container_console.png)

## Salida 2: Archivo Compartido (log.txt)

![Archivo compartido](assets/Screenshot_Output_2_shared_file.png)

## Salida 3: Respuesta HTTP

![Respuesta HTTP](assets/Screenshot_Output_3_HTTP_response.png)
