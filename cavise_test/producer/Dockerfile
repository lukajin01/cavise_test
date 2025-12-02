FROM python:3.10

WORKDIR /app

RUN apt-get update && apt-get install -y protobuf-compiler
RUN pip install protobuf

COPY participant.proto .
RUN protoc --python_out=. participant.proto

COPY producer/producer.py .

CMD ["python", "producer.py"]

