# API de gestión de aprendices

Proyecto FastAPI para registrar, consultar, actualizar y eliminar aprendices en MongoDB. Incluye un cliente de consola (`src/views/view.py`) que consume la API.

# T1 - PyFastAPI

🚀 **API desplegada:** [https://t1-pyfastapi-1-gogc.onrender.com](https://t1-pyfastapi-1-gogc.onrender.com)

📚 **Documentación Swagger:** [Ver documentación de la API](https://t1-pyfastapi-1-gogc.onrender.com/docs)

---

## 1. Abrir el proyecto

Abre en VS Code la carpeta que contiene `requirements.txt` y `src`.

## 2. Preparar el entorno

En PowerShell, desde la raíz del proyecto:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
```

Si PowerShell bloquea la activación, puedes ejecutar los comandos usando `py -m pip` sin activar el entorno, o habilitar la ejecución para tu usuario según las políticas de tu equipo.

## 3. Configurar una nueva conexión con MongoDB Atlas

1. Entra a [MongoDB Atlas](https://cloud.mongodb.com/).
2. Inicia sesión o crea una cuenta.
3. Crea un proyecto y selecciona **Build a Database**.
4. Crea un clúster (el plan gratuito es suficiente para practicar).
5. En **Database Access**, crea un usuario de base de datos y guarda su usuario y contraseña.
6. En **Network Access**, agrega la IP desde la que te conectarás. Para pruebas puedes agregar tu IP actual; evita dejar acceso abierto a todas las IP si no es necesario.
7. En el clúster, pulsa **Connect**, selecciona **Drivers**, elige Python y copia la cadena de conexión.
8. En la raíz del proyecto, crea un archivo llamado `.env`. Puedes copiar `.env.example` y renombrarlo.
9. En `.env`, reemplaza la URI de ejemplo por la URI de Atlas. Cambia `USUARIO`, `CONTRASENA` y `CLUSTER` por los datos reales. Si la contraseña contiene caracteres especiales, debes codificarlos para una URI.
10. Guarda el archivo. No lo subas a GitHub.

Ejemplo de `.env` (usa tus propios datos):

```env
MONGO_URI=mongodb+srv://USUARIO:CONTRASENA@cluster0.xxxxx.mongodb.net/?retryWrites=true&w=majority
```

El proyecto utiliza la base de datos `dataapren` y la colección `trainee`. No necesitas crearla manualmente: MongoDB la crea al insertar el primer registro.

### Comprobar la conexión

Con el entorno preparado y `.env` configurado, ejecuta desde la raíz:

```powershell
py -c "from src.models.database import client; print(client.admin.command('ping'))"
```

Si aparece una respuesta con `ok: 1.0`, la conexión funciona. Si aparece un error, revisa la URI, el usuario y contraseña, la IP permitida en **Network Access** y que el clúster esté activo.

## 4. Iniciar la API

Desde la raíz del proyecto:

```powershell
py -m uvicorn src.main:app --reload
```

Abre:

- API: http://127.0.0.1:8000
- Documentación: http://127.0.0.1:8000/docs
- Documentación alternativa: http://127.0.0.1:8000/redoc

Deja abierta la terminal donde se ejecuta Uvicorn.

## 5. Usar el menú de consola

Abre una segunda terminal en la raíz del proyecto y ejecuta:

```powershell
py -m src.views.view
```

El menú permite registrar, listar, consultar, actualizar y eliminar aprendices mediante las rutas HTTP de la API.

## 6. Trabajar con Git y GitHub desde PowerShell

Ejecuta estos comandos desde la raíz del proyecto.

### Primera vez: preparar el repositorio

```powershell
git init
git status
git add .
git status
git commit -m "Primer commit del proyecto"
```

Crea un repositorio vacío en GitHub. Luego conecta el repositorio local con el remoto (reemplaza la URL por la tuya):

```powershell
git branch -M main
git remote add origin https://github.com/USUARIO/REPOSITORIO.git
git push -u origin main
```

Si ya existe un remoto llamado `origin`, no repitas `git remote add origin`. Comprueba su dirección con:

```powershell
git remote -v
```

### Cada vez que hagas cambios

```powershell
git status
git add .
git status
git commit -m "Describe brevemente el cambio"
git push
```

- `git status`: muestra qué archivos cambiaron.
- `git add .`: prepara los cambios para el commit.
- `git commit -m "..."`: guarda una versión de los cambios.
- `git push`: envía los commits a GitHub.
- `git pull`: trae cambios del repositorio remoto.

Antes de trabajar en un proyecto que también modificas desde otro equipo o desde GitHub, ejecuta:

```powershell
git pull
```

### Si Git rechaza el push

Primero revisa el estado:

```powershell
git status
git pull --rebase origin main
```

Si termina correctamente:

```powershell
git push
```

Si aparecen conflictos, abre los archivos indicados, resuelve las marcas de conflicto, guarda y ejecuta:

```powershell
git add .
git rebase --continue
git push
```

No uses `git push --force` como solución rápida: puedes sobrescribir trabajo remoto.

## 7. Rutas de la API

| Método | Ruta | Función |
|---|---|---|
| GET | `/` | Verificar que la API responde |
| POST | `/Trainees/` | Registrar aprendiz |
| GET | `/Trainees/` | Listar aprendices |
| GET | `/Trainees/{id}` | Consultar por ID |
| PUT | `/Trainees/{id}` | Actualizar por ID |
| DELETE | `/Trainees/{id}` | Eliminar por ID |

## 8. Solución rápida de errores

- `py` no reconocido: prueba `python --version`.
- `No module named uvicorn`: instala dependencias con `py -m pip install -r requirements.txt`.
- `No module named src`: asegúrate de estar en la raíz del proyecto.
- `ERR_CONNECTION_REFUSED`: inicia Uvicorn y deja esa terminal abierta.
- Error de MongoDB: comprueba la URI del `.env`, credenciales, IP permitida y estado del clúster.
- Error de autenticación: verifica el usuario de **Database Access**; no es necesariamente el mismo usuario con el que inicias sesión en Atlas.

## Seguridad

El archivo `.env` está excluido por `.gitignore`. No publiques credenciales ni URI privadas. Si una contraseña ya estuvo en un repositorio público, cámbiala en Atlas. Si el secreto ya fue subido a Git, eliminarlo del archivo actual no lo borra del historial del repositorio.
