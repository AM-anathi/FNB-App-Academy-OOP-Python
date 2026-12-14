from fastapi import FastAPI, HTTPException, Request

from fastapi.middleware.cors import CORSMiddleware

from fastapi.responses import JSONResponse

from fastapi import FastAPI, Query


from pydantic import BaseModel, Field, field_validator


from pathlib import Path


import json

import os

import hashlib

import hmac




app = FastAPI(
    title= "Local Events API", 
    description= "A JSON REST API used to manage trusted emergency contacts and alert history ", 
    version = "1.0.0"
)

# establish the gateway 
@app.get("/")
def root() -> dict:
    """A landing page pointing at the real docs/endpoints""" # needs to have access to the different pathways on the website 
    return{
        "name":"Safety Contacts API", 
        "docs": "/docs", 
        "endpoints":["/contacts", "/contacts/{contact_id}", "/alerts","/health"]
    }

@app.get("/health")
def health()-> dict:
    """Check whether the server is up.""" # scanning if the server is up or not 
    return{"status": "ok"}

#modeling the contacts

class Contact(BaseModel):
    id : str 
    name: str 
    phone_number:str
    relationship : str
    is_favourite: bool = Field(default = False, description = "Whether this contact is marked as a favourite or not. ") 


# Sample data + List of Events 
DATA_FILE = Path(__file__).resolve().parent/"data"/"contacts.json" # used to get the stored file
CONTACTS: list[dict]= json.loads(DATA_FILE.read_text(encoding="utf-8"))

#checking 
@app.get("/contacts", response_model=list[Contact])
def list_contacts(
    relationship: str | None = Query(default = None, description = "Filter by relationship name"), 
    is_favourite: bool | None = Query (default = None, description = "Filter by saved as favourite contact"),

) -> list[dict]:
    contacts = CONTACTS
    if relationship: # was a relationship filter provided?
        contacts = [e for e in contacts if e ["relationship"].lower() == relationship.lower()] # list comprehension, 

    if is_favourite:
        contacts = [e for e in contacts if e ["is_favourite"]] #checks if the favourite filter was switched on
    return contacts # sends back whatever is left

# what happends if you only had one contact
def find_contact_or_404(contact_id:str)-> dict:
    for contact in CONTACTS:
        if contact["id"] == contact_id:
            return contact 
    raise HTTPException(status_code = 404, detail=f"No contact found with id '{contact_id}'. ")

@app.post("/contacts/{contact_id}/favourite", response_model =Contact)
def favourite_contact(contact_id) -> dict:
    contact = find_contact_or_404(contact_id)
    contact["is_favourite"] = True
    return contact 

@app.delete ("/contacts/{contact_id}/favourite", response_model=Contact)
def unfavourite_contact(contact_id) -> dict:
    contact = find_contact_or_404(contact_id)
    contact["is_favourite"] = False
    return contact 

# Allowing the frontend to call the API
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

# implementing security features

class UserCredentials(BaseModel):
    email: str = Field (min_length= 3)
    password: str = Field (min_length= 6, description= "Plain-text password")

    @field_validator ("email")
    @classmethod
    def _email_looks_valid(cls, value: str)-> str:
        candidate = value.strip().lower()
        if "@" not in candidate or "." not in candidate.split("@")[-1]:
            raise ValueError("Must be a valid email adress")
        
        return candidate

class UserPublic(BaseModel):
    email:str
    
_ITERATIONS = 200_000 #hashing, taking in a password and coding it using a function and storing it in a database 

def hash_password(password:str) -> str:
    salt = os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, _ITERATIONS)
    return f"{salt.hex()}${digest.hex()}"

# how varify a password 
def verify_password(password: str, stored_hash:str)-> bool:
    try:
        salt_hex, disgest_hex = stored_hash.split("$")
        salt = bytes.fromhex(salt_hex)
        expected_digest = bytes.fromhex(disgest_hex)
    except(ValueError, AttributeError):
        return False 
    actual_digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt,_ITERATIONS )
    return hmac.compare_digest(actual_digest, expected_digest)

#login and Register 
USERS : dict[str,str]={}


@app.post("/auth/register", response_model= UserPublic, status_code=201)
def register(credentials : UserCredentials) -> UserPublic:
    if credentials.email in USERS: 
        raise HTTPException(status_code = 409, detail =f"An account already exists.")
    #if not found
    USERS[credentials.email] = hash_password(credentials.password)
    return UserPublic(email= credentials.email)

@app.post("/auth/login", response_model=UserPublic)
def loging (credentials: UserCredentials)-> UserPublic:
    stored_hash = USERS.get(credentials.email)
    if stored_hash is None or not verify_password(credentials.password, stored_hash ):
        raise HTTPException(status_code = 401, detail = f"Invalid email or password") # handeling both at the same time
    return UserPublic(email=credentials.email) 

# exception handler 
@app.exception_handler(Exception)
async def unhandled_exception_handler(request:Request, exc: Exception)-> JSONResponse:
    return JSONResponse(status_code = 500, content={"detail": "somthing went wrong on the server"})

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app,host="127.0.0.1", port= 8000)