#the feature that shows up when the password is forgotten 
import flet as ft 
import json
import os
from pathlib import Path

# components -> src, then into data/users.json
DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "users.json"
import flet as ft

def get_assets_dir() -> Path:
    default_assets_dir = Path(__file__).parent / "assets"   # fallback for local runs
    return Path(os.environ.get("FLET_ASSETS_DIR", str(default_assets_dir))).resolve()

def load_users():
    with open(DATA_FILE, "r") as f:
        return json.load(f)

USERS = load_users()

def update_users(user):
    # update global user
    for i, existing in enumerate(USERS["users"]):
        if existing["username"] == user["username"]:
            USERS["users"][i] = user
            break

    # update the file in folder
    with open(DATA_FILE, "w") as f:
        json.dump(USERS, f, indent=2)

    # print(DATA_FILE, DATA_FILE.exists())

# searching for the user on the database 
def check_username (username):
    for user in USERS["users"]:
        if user["username"].lower()== username.lower():
            return user

    return None

def rest_password (page: ft.Page):


 #checking if the user is on the name list 
    username = ft.TextField(
       hint_text="Username",
       helper_style=ft.TextStyle(color=ft.Colors.RED),
       border_radius=ft.BorderRadius.all(10),

    )
   #want to check if the password is correct
    password = ft.TextField(
        hint_text="Password",
        password = True,
        helper_style=ft.TextStyle(color=ft.Colors.RED),
        border_radius=ft.BorderRadius.all(10),
    
    )

    confirm_password = ft.TextField(
        hint_text="Confrim Password",
        password= True,
        helper_style=ft.TextStyle(color=ft.Colors.RED),
        border_radius=ft.BorderRadius.all(10),
    
    )

    error_message = ft.Text(
        "Username not found",
        size=15,
        weight=ft.FontWeight.BOLD,
        color=ft.Colors.RED,
        #we wont see it but its there, only visible when details are incorrect
         visible=False,
    )

    def on_cancel(e):
        page.pop_dialog()

    def on_save(e):
      #want to check if the passwords are the same
        if password.value != confirm_password.value:
            error_message.visible = True
            error_message.value = "Passwords do not match"
            error_message.update()
            return
        #if they match
        else:
            error_message.visible = False 
            error_message.update()

        user = page.session.store.get("user")

        #update password 
        user["password"] = password.value

        # update global and database
        update_users(user)
        #overriding 
        page.session.store.set("user", user)

        page.pop_dialog()       






    #when the next button is clicked 

    def on_next(e):
        if not username.value:
            username.helper = "Username cannot be left empty"
            username.update()
            return
        else:
            username.helper = None #nothing will show 
            username.update()


    #check against database 
        user = check_username(username.value)


    # tell user that they are not found 
        if not user:
            error_message.visible = True 
            error_message.update()
            return
        else :
            error_message.visible = False 
            error_message.update()

         #session storage, alive for the life span of the app

        page.session.store.set("user", user)

    #allowing the user to change their password 
    #prepare dialog/modal
        modal.title = "update password"
        modal.content = ft.Column (
            tight = True, 
            controls=[
                password, 
                confirm_password, 
                error_message
        ]
    )

        modal.actions=[
            ft.Button(
               content = "Cancel", 
               on_click=  on_cancel
           ), 
           ft.Button(
              content = "Save",  
              on_click= on_save
            ), 
        ]

        page.update()



# buidling the dialogue model
    modal = ft.AlertDialog(
        modal = True,
        title = "Confrim username", 
        content= ft.Column(
            tight= True, 
            controls= [
                username , 
                error_message, 
            ]
        ), 
        #username must then confrim with a click
        actions = [
            ft.Button(
               content = "Cancel", 
               on_click=  on_cancel
            ), 
            ft.Button(
               content = "Next",
               on_click= on_next    #allows the user to reset the password 
            ), 
        ]
    )

    return modal

