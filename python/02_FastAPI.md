# FastAPI
FastAPI allows creating web application quickly. It was first introduced in 2018 and has become most popular framework in python ever since.
Installing FastAPI
```sh
pip install fastapi
```

## Creating an API with FastAPI
```py
from fastapi import FastAPI

app = FastAPI()

@app.get("/hi")
def hello:
  return "Hello"
```

The above code creates a very simple get endpoint at `localost:8000/hi` and return "Hello" in response

## HTTP requests

### Passing path parameters
```py
from fastapi import FastAPI

app = FastAPI()

@app.get("/hi/{who}")
def hello(who : str):
  return f"Hello! {who}"
```

The above code will accept a string as input from the path parameter and return the answer.

### Passing query parameter
```py 
from fastapi import FastAPI

app = FastAPI()

@app.get("/hi"):
def hello(who : str):
  return f"Hello {who}"
```

The above code will accept a string as input from the query parameters and return the answer.

### Passing body in the request with POST request
```py
from fastapi import FastAPI, Body

app = FastAPI()

@app.post("/hi")
def hello(who: str = Body(embed=True)):
  return f"Hello {who}"
```

The above code accepts the who parameter as part of the input body.

### Argument as a header parameter
```py
from fastapi import FastAPI, Header

app = FastAPI()

@app.post("/hi")
def hello(who:str = Header()):
  return f"Hello {who}"
```

The above code accepts the who as a header parameter.

## HTTP Responses

### Status code

