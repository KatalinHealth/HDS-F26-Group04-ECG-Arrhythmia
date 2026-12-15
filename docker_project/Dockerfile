FROM python:3.13-slim
WORKDIR /app

COPY requirements.txt ./
RUN python -m pip install --no-cache-dir -r requirements.txt

COPY run_project.py test.csv logistic_regression_model.joblib decision_tree_model.joblib ./

CMD ["python", "run_project.py"]
