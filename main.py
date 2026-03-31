from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"project": "fastapi-microservices is running"}

# Example microservices endpoint
@app.get("/service1")
def service1():
    return {"service": "service1 response"}
@app.get("/service2")
def service2():
    return {"service": "service2 response"}
