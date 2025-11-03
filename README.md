# Juegos de cartas — Aplicación básica para Azure App Service (Python 3.13)

Pequeña aplicación Flask que muestra una pantalla de bienvenida "Juegos de cartas". Está organizada para desplegar en Azure App Service.

Contenido del proyecto:
- `app.py` — Aplicación Flask.
- `templates/index.html` — Plantilla con la pantalla de bienvenida.
- `requirements.txt` — Dependencias (Flask y gunicorn).
- `Procfile` — Comando de inicio (gunicorn) para entornos Linux en App Service.

Ejecución local
1. Crear y activar un entorno virtual (Windows PowerShell):

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
```
2. Instalar dependencias:

```powershell
pip install -r requirements.txt
```
3. Ejecutar la app en modo desarrollo:

```powershell
python app.py
```

Abre http://localhost:8000 en tu navegador.

Despliegue en Azure App Service (sugerencia, usando la CLI de Azure)
1. Inicia sesión:

```powershell
az login
```

2. Crear un recurso (ejemplo con Linux y plan gratuito) y desplegar:

```powershell
# Crea un grupo de recursos
az group create --name rg-juegos --location westeurope

# Crea la app web (reemplaza <APP_NAME> por un nombre único)
az webapp up --name <APP_NAME> --resource-group rg-juegos --runtime "PYTHON|3.13" --sku F1
```

La opción `az webapp up` detecta el archivo `requirements.txt` y el `Procfile` y hará el despliegue.

Nota: Si usas un plan Windows en App Service, la detección del framework puede variar; para entornos Linux, el `Procfile` con `gunicorn` funciona correctamente.

Siguientes pasos opcionales
- Añadir rutas para jugar, APIs, y persistencia.
- Añadir tests simples con pytest.
- Añadir CI con GitHub Actions para despliegues automáticos.

Preparar para subir a Git y desplegar (rápido)

1. Inicializar repositorio Git y hacer el primer commit (ejecutar en PowerShell en la carpeta del proyecto):

```powershell
git init
git add .
git commit -m "Initial commit: app de bienvenida - Juegos de cartas"
# Si ya tienes un remoto, añade y sube. Ejemplo:
# git remote add origin https://github.com/<usuario>/<repo>.git
# git branch -M main
# git push -u origin main
```

2. Subida a Azure (ejemplo rápido):

```powershell
# Inicia sesión en Azure
az login

# Subir y crear App Service (Linux) con runtime Python 3.13
az webapp up --name <APP_NAME> --resource-group rg-juegos --runtime "PYTHON|3.13" --sku F1
```

Notas finales
- El archivo `Procfile` con `gunicorn` está preparado para App Service en Linux. Si vas a usar Windows App Service, revisa la configuración de inicio de App Service en el portal.
- `wsgi.py` se añadió como entrypoint alternativo que expone `application` para servidores WSGI.
- `runtime.txt` incluye la versión de Python objetivo (python-3.13) para mayor claridad.

Si quieres, puedo añadir un workflow de GitHub Actions para desplegar automáticamente cuando hagas push a `main`.
