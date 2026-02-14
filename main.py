#FASTAPI
# python -m venv env
# env\scripts\activate
# Get-ExecutionPolicy
# Set-ExecutionPolicy RemoteSigned
# Set-ExecutionPolicy Unrestricted

from fastapi import FastAPI, Request
from pydantic import BaseModel
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
app=FastAPI()
#http verb - GET, POST, UPDATE, DELETE, PUT(ROUT - root)
template = Jinja2Templates(directory="templates")
app.mount("/static",StaticFiles(directory="static"),name="static")
@app.get("/responses", response_class=HTMLResponse)
def basicRendering(request: Request):
    return template.TemplateResponse("home.html",
                                      {"request": request, "name":"Ijesha Grandland Association Development"})



@app.get("")
@app.get("/")
def rootAPI():
    return[{
        "message": "This is the first fastAPI class"
    },
    {"\nbio":"Code ninja Backend Developer. GoLang"}]

class payment(BaseModel):
    total: float

    class productionDetails(BaseModel):
        image: str
        price: float
        description: str
        rating: float

usernames=[]


@app.post("/user")
def create_user(username: str):
    usernames.append(username)
    return usernames
def db_conn():
    db_string="conn://db.py"
    print