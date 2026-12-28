FROM python:3.12-slim

WORKDIR /code

COPY . .

RUN pip install --no-cache-dir -r requirements.txt
RUN python -m spacy download en_core_web_sm