FROM python:3.13-slim-bookworm

WORKDIR /flask_working_dir

COPY requirements.txt requirements.txt
RUN pip install -r requirements.txt

EXPOSE 5000
COPY . ./flask_working_dir

CMD ["python3", "main.py"]
