# 1️⃣ Start from a Python base image
FROM python:3.10-slim

# 2️⃣ Set working directory inside the container
WORKDIR /code

# 3️⃣ Copy requirements file and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4️⃣ Copy the rest of your project into the container
COPY . .

# 5️⃣ Expose the port FastAPI will run on
EXPOSE 8000

# 6️⃣ Command to run your FastAPI app
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
