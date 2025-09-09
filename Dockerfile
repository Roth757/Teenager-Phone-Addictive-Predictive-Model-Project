
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY Teen_addictive_api.py ./
COPY D:\Final Project KIT\EDA\Teen_Addictive_model.joblib ./
EXPOSE 8000
CMD ["uvicorn", "Teen_addictive_api:app", "--host", "0.0.0.0", "--port", "8000"]
