FROM python:3.9

# Crea el directorio de trabajo
WORKDIR /code

# Copia los archivos de dependencias
COPY requirements.txt .

# Instala dependencias
RUN pip install --upgrade --no-cache-dir -r requirements.txt

# Copia el código de la app
COPY ./app ./app

# Comando para correr Uvicorn
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]