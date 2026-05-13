FROM public.ecr.aws/docker/library/python:latest
RUN pip install boto3
COPY index.py /app/index.py
WORKDIR /app
CMD ["python", "index.py"]
