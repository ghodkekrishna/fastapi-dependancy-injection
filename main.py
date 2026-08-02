import logging
import os

# Configure logging to both console and file
log_dir = "logs"
if not os.path.exists(log_dir):
    os.makedirs(log_dir)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(os.path.join(log_dir, "app.log")),
        logging.StreamHandler()
    ]
)

from fastapi import FastAPI, Depends

app = FastAPI()

logger = logging.getLogger(__name__)

@app.get("/")
def main():
    return {"message": "Welcome to the API"}

fruits = ["apple", "banana", "cherry"]

def get_fruits():
    return fruits

@app.get("/fruits")
def add_fruits(fruit: str, list = Depends(get_fruits)):
    logger.info("Fetching fruits...")
    list.append(fruit)
    return {"message": f"{fruit} added to the list", "fruits": list}

# Creating a sub-dependency for price
async def sub_dependency_price(price: int):
    if price == 0:
        return 50
    else:
        return price

# Creating dependency of fruits
async def dependency_fruits(fruit: str, price: int = Depends(sub_dependency_price)):
    return {"Fruit": fruit, "Price": price}

# Call FastAPI app using Pydantic
@app.get("/get-fruits")
async def fetch_authors(fruits_list: dict = Depends(dependency_fruits)):
    # syntax for logger info
    # where we can check these logs?
    # You can check the logs in the console where you run your FastAPI application.
    # The logger will output messages to the standard output (stdout) by default. 
    # If you want to log to a file, you can configure the logging settings accordingly.
    logger.info("Fruits fetched successfully.")
    return fruits_list

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)