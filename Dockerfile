FROM python:3.11-slim


WORKDIR /app


COPY requirements.txt ./requirements.txt

# 4. Install the Python dependencies.
RUN pip install --no-cache-dir --upgrade -r requirements.txt

# 5. Copy the rest of our application code.
COPY . .


EXPOSE 8501

CMD ["streamlit", "run", "app.py"]