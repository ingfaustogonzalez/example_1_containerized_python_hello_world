# Projet Podman + Python: Hello World avec Journaux (Logs)

[English 🇬🇧](README.md) | [Español 🇪🇸](README-ES.md)

Ce projet démontre comment exécuter une application Python dans des conteneurs en utilisant Podman et podman-compose, avec des sorties via:

1. La console du conteneur.
2. Un fichier partagé (log.txt).
3. Une réponse HTTP.

---

# ▶️ Comment exécuter le projet

## 1. Initialiser la machine Podman (première fois seulement)

Dans le terminal, allez dans le dossier où se trouve le répertoire:

```bash
example_1_containerized_python_hello_world
```

puis,

```bash
cd example_1_containerized_python_hello_world
podman machine init   # Si aucune machine n’a encore été créée
```

## 2. Démarrer la machine virtuelle

```bash
podman machine start
```

## 3. Démarrer les conteneurs du projet

```bash
podman-compose up
```

# 🌐 Accès à l’application

Une fois que le conteneur est en cours d’exécution, ouvrez votre navigateur web et accédez à:

```bash
http://127.0.0.1:8000
```

ou également:

```bash
http://localhost:8000
```

# 🛑 Arrêter le projet

Pour arrêter les conteneurs:

```bash
Ctrl + C
```

# Captures d’écran

## Sortie 1: Console du conteneur

![Console du conteneur](assets/Screenshot_Output_1_container_console.png)

## Sortie 2: Fichier partagé (log.txt)

![Fichier partagé](assets/Screenshot_Output_2_shared_file.png)

## Sortie 3: Réponse HTTP

![Réponse HTTP](assets/Screenshot_Output_3_HTTP_response.png)
