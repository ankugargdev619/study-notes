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
```py
from fastapi import FastAPI

app = FastAPI()

@app.get("/happy")
def happy(status_code=200):
  return ":)"
```

This returns the status code in the response and the default values is 200.

### Headers
```py
from fastapi import FastAPI, Response

app = FastAPI()

@app.get("/header/{name}/{value}")
def header(name : str, value: str, response: Response):
  response.headers[name] = value
  return "normal body"
```

This returns the normal body along with the values added in the header.

### Response models
```py
## model/tag.py
from datetime import datetime
from pydantic import BaseClass

class TagIn(BaseClass):
  tag : str

class Tag(BaseClass):
  tag : str
  created : datetime
  secret : str

class TagOut(BaseClass):
  tag : str
  created : datetime

## web/tag.py
import datetime
from model.tag import TagIn, Tag, TagOut
import service.tag as service

@app.post('/')
def create(tag_in: TagIn) -> TagIn:
  tag: Tag = Tag(tag=tag_in.tag, created=datetime.utcnow(),
  secret="shhhh")
  service.create(tag)
  return tag_in

@app.get('/{tag_str}', response_model=TagOut)
def get_one(tag_str: str) -> TagOut:
  tag: Tag = service.get(tag_str)
  return tag
```

This response model setup is useful where the data needs to be filtered to protect any sensitive data from leaving to client side which could be a security threats.
