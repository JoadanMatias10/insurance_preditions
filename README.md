# Despliegue del modelo de costos de seguro

Aplicación Flask para estimar cargos médicos con el modelo entrenado a partir de
`insurance.csv`.

El formulario utiliza las variables:

- Edad
- Sexo
- Índice de masa corporal (IMC)
- Número de hijos o dependientes
- Hábito de fumar
- Región

## Ejecutar localmente

```bash
pip install -r requirements.txt
python app.py
```

Después abre:

```text
http://127.0.0.1:5000/
```

No abras `templates/formulario.html` directamente. La forma recomendada es
entrar a la dirección anterior para que Flask entregue el formulario y atienda
la ruta `/predict`.

Si utilizas la extensión Live Server, también debes mantener `app.py`
ejecutándose en otra terminal en el puerto `5000`.

## Despliegue en Render

Render despliega esta carpeta desde un repositorio de GitHub. Al crear el
servicio selecciona **New > Web Service** y utiliza:

```text
Language: Python 3
Branch: main
Build Command: pip install -r requirements.txt
Start Command: gunicorn app:app
Health Check Path: /health
```

El archivo `Procfile` también contiene el comando requerido:

```text
web: gunicorn app:app
```

Los archivos necesarios para producción son `app.py`, `model.pkl`,
`requirements.txt`, `Procfile`, `.python-version`, `templates/formulario.html`
y `.gitignore`.

El dataset y el notebook no son necesarios para ejecutar la aplicación porque
el modelo entrenado ya está guardado en `model.pkl`.
