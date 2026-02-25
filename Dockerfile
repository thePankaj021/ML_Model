FROM python:3.10

WORKDIR /app
COPY . .

RUN pip install -r requirements.txt
RUN python model.py

CMD ["python", "app.py"]