FROM python:3.12.6-slim
WORKDIR /app

# Instalar dependencias del sistema necesarias para mysqlclient
RUN apt-get update     && apt-get install -y default-libmysqlclient-dev pkg-config gcc     && rm -rf /var/lib/apt/lists/*

# Instalar dependencias de Python
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el código del proyecto
COPY . /app/
