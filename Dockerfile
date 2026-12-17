FROM python:3.13-slim
WORKDIR /app
COPY delay.py test_delay.py ./
ENTRYPOINT ["python", "delay.py"]
CMD ["120"]
