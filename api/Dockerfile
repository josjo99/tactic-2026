FROM python:3.14.1-trixie

WORKDIR /app

COPY tactic/ ./

# Prevents Python from writing pyc files to disk
ENV PYTHONDONTWRITEBYTECODE=1
#Prevents Python from buffering stdout and stderr
ENV PYTHONUNBUFFERED=1

RUN pip install --root-user-action ignore --upgrade pip

RUN pip install --no-cache-dir --root-user-action ignore -r requirements.txt 

EXPOSE 8000

CMD ["sh", "-c", "python3 manage.py makemigrations && python3 manage.py migrate && python3 manage.py runserver 0.0.0.0:8000"]