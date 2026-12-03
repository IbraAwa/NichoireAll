FROM python:3.12-slim

WORKDIR /code

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# On ne tourne pas en « root » (administrateur) : si l'API était piratée, l'attaquant aurait peu de droits
RUN useradd --create-home nichoir && mkdir -p /data && chown nichoir /data
USER nichoir

EXPOSE 8000
# Un seul processus (SQLite n'aime pas plusieurs écrivains), 4 fils pour plusieurs nichoirs à la fois
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "1", "--threads", "4", "app:create_app()"]
