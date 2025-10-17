from fastapi import FastAPI
import uvicorn

#create backend server
app = FastAPI()

@app.get("/")
#inital enpoint
def read_root():
    return {"message": "Hello, World!"}

#run the server
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)