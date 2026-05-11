# Podman + Python Project: Hello World with Logs

[Español 🇪🇸](README-ES.md) | [Français 🇫🇷](README-FR.md)

This project demonstrates how to run a Python application inside containers using Podman and podman-compose, with output through:

1. The container console.
2. Shared file (log.txt).
3. HTTP response.

---

# ▶️ How to Run the Project

## 1. Initialize the Podman Machine (first time only)

In the terminal, go to the folder where the following directory is stored:

```bash
example_1_containerized_python_hello_world
```

then,

```bash
cd example_1_containerized_python_hello_world
podman machine init   # If no machine has been created yet
```

## 2. Start the Virtual Machine

```bash
podman machine start
```

## 3. Start the Project Containers

```bash
podman-compose up
```

# 🌐 Access the Application

Once the container is running, open your web browser and go to:

```bash
http://127.0.0.1:8000
```

or alternatively:

```bash
http://localhost:8000
```

# 🛑 Stop the Project

To stop the containers:

```bash
Ctrl + C
```

# Screenshots

## Output 1: Container Console

![Container Console](assets/Screenshot_Output_1_container_console.png)

## Output 2: Shared file (log.txt)

![Shared file](assets/Screenshot_Output_2_shared_file.png)

## Output 3:  HTTP response

![HTTP response](assets/Screenshot_Output_3_HTTP_response.png)
