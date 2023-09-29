FROM docker.io/library/python:3.8.9@sha256:49d05fff9cb3b185b15ffd92d8e6bd61c20aa916133dca2e3dbe0215270faf53
COPY . /opt/app
WORKDIR /opt/app

RUN pip install --no-cache-dir -r requirements.txt
CMD ["python3", "new.py"]
