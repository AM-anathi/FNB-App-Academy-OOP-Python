import os
import flet as ft
import httpx

API_BASE_URL = "http://127.0.0.1:8000" #what we use to communicate with the backend


# Page setup 
def configure_page(page:ft.Page) -> None:
    page.title = "Contact Page"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER 
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window.width = 450
    page.window.height = 700


#what will we see when we use the app 
#Login Screen 

def build_login_view(page:ft.Page, state:dict) -> ft.Control :
    email_input = ft.TextField(
        label = "Email Address", 
        hint_text= "example@gmail.com", 
        prefix_icon= ft.Icons.EMAIL_OUTLINED, 
        border_radius = 10, 
        keyboard_type= ft.KeyboardType.EMAIL,
    )

    password_input = ft.TextField(
        label = "Password", 
        password= True,
        can_reveal_password= True,
        prefix_icon=ft.Icons.LOCK_OPEN_ROUNDED,
        border_radius= 10,
    )
    error_text = ft.Text(
        value ="",
        color=ft.Colors.RED_ACCENT_400, 
        size = 12, 
        visible= False,
        
    )

    def show_error(message: str) -> None:
        error_text.value = message 
        error_text.visible = True 
        page.update()

    login_button = ft.Button(
        content = "Log In", 
        width = 300, 
        height = 50, 
        elevation= 2,
        style= ft.ButtonStyle(
            shape = ft.RoundedRectangleBorder(radius=10),
            color = ft.Colors.WHITE,
            bgcolor = ft.Colors.BLUE_900,
        ),
        on_click= lambda e: page.run_task(handle_login_click, e)  # lamdba function is used when you want to leave things
    )   

    async def handle_login_click(e:ft.ControlEvent) -> None:  #async function
#what should happend 
        email = (email_input.value or "").strip()
        password = password_input.value or ""

        if not email or not password :
            show_error("Please fill in all the fields.")
            return 

        if "@" not in email or "."not in email.split("@")[-1]: # validing the input of an email
            show_error("Please enter a valid email address.")
            return

        error_text.visible = False
        login_button.disabled = True 
        page.update()

        try: 
           confirmed_email = await api_login(email, password)
        except Exception as ex:
            show_error(str(ex))
            login_button.disabled = False 
            page.update()
            return 

        login_button.disabled = False 
        state["user_email"] = confirmed_email
        await show_contacts(page, state)

    signup_link = ft.Button(
        content= "Don't have an account? Sign up",
        elevation= 0,
        style= ft.ButtonStyle(color= ft.Colors.BLUE_700, bgcolor= ft.Colors.TRANSPARENT),
        on_click= lambda e: show_signup(page, state)
    )

    return ft.Card(
        content= ft.Container(
            content= ft.Column(
                controls= [
                    ft.Container(height=10),
                    ft.Text("Welcome Back", size= 30, weight= ft.FontWeight.BOLD, color= ft.Colors.BLUE_900),
                    ft.Text("Log in to see your contacts", size= 14, color= ft.Colors.GREY_600),
                    ft.Container(height= 15),
                    email_input,
                    password_input,
                    error_text,
                    ft.Container(height= 5),
                    login_button,
                    signup_link,
                    ft.Container(height= 10),
                ],
                horizontal_alignment= ft.CrossAxisAlignment.CENTER,
                spacing= 15,
            ),
            padding= 30,
            width= 380,
        ),
        elevation= 10,
    )
        


    
 #Sign up screen 

def build_signup_view(page:ft.Page, state:dict) ->ft.Control:
    email_input = ft.TextField(
        label = "Email Address", 
        hint_text= "example@gmail.com", 
        prefix_icon= ft.Icons.EMAIL_OUTLINED, 
        border_radius = 10, 
        keyboard_type= ft.KeyboardType.EMAIL,
    )

    password_input = ft.TextField(
        label = "Password", 
        password= True,
        can_reveal_password= True,
        prefix_icon=ft.Icons.LOCK_OPEN_ROUNDED,
        border_radius= 10,
        hint_text= "At least 6 characters "
    )    

    configure_password_input = ft.TextField (
        label = "Confirmation of Password", 
        password = True, 
        can_reveal_password= True, 
        prefix_icon= ft.Icons.LOCK_OUTLINE_ROUNDED,
        border_radius= 10,  
    )
    error_text = ft.Text(
        value ="",
        color=ft.Colors.RED_ACCENT_400, 
        size = 12, 
        visible= False,
    )


    def show_error(message: str) -> None:
            error_text.value = message 
            error_text.visible = True 
            page.update()
    
    signup_button = ft.Button(
        content = "Sign Up", 
        width = 300, 
        height = 50, 
        elevation= 2,
        style= ft.ButtonStyle(
            shape = ft.RoundedRectangleBorder(radius=10),
            color = ft.Colors.WHITE,
            bgcolor = ft.Colors.BLUE_900,
        ),
        on_click= lambda e: page.run_task(handle_signup_click, e)  
    )


    async def handle_signup_click ( e: ft.ControlEvent)-> None:
        email = (email_input.value or "").strip()
        password = password_input.value or ""
        confirmed_password = configure_password_input.value or ""

        if not email or not password or not confirmed_password :
            show_error("Please fill in all the fields.")
            return 

        if "@" not in email or "."not in email.split("@")[-1]: # validing the input of an email
            show_error("Please enter a valid email address.")
            return

        
        if len(password) < 6:
            show_error("Password Must be at least 6 characters.")
            return

        if password != confirmed_password:
            show_error("Passwords do not match.")
            return

        error_text.visible = False
        signup_button.disabled = True 
        page.update()  

        try:
            confirmed_email= await api_register(email,password)

        except Exception as ex:
           show_error(str(ex))
           signup_button.disabled = False 
           page.update()
           return 

        signup_button.disabled = False 

        state["user_email"] = confirmed_email
        await show_contacts(page, state)

    login_link = ft.Button(
        content= " Already have an account? Log in", 
        elevation =  0, 
        style = ft.ButtonStyle(color = ft.Colors.BLUE_700, bgcolor= ft.Colors.TRANSPARENT),
        on_click= lambda e: show_login(page, state),
    )
    return ft.Card(
        content= ft.Container(
            content= ft.Column(
                controls =[
                    ft.Container(height=10), 
                    ft.Text("Create Account",size = 30, weight= ft.FontWeight.BOLD, color= ft.Colors.BLUE_900), 
                    ft.Text ("Sign up to see contacts", size = 14, color = ft.Colors.GREY_600), 
                    ft.Container(height = 15), 
                    email_input, 
                    password_input,
                    configure_password_input, 
                    error_text, 
                    ft.Container(height = 5), 
                    signup_button, 
                    login_link, 
                    ft.Container(height = 10), 
                ], 
                horizontal_alignment = ft.CrossAxisAlignment.CENTER, 
                spacing = 15, 
            ),
            padding = 30, 
            width = 380, 
        ), 
        elevation = 10,
    )
        



# Navigating between  login and sign up

def set_content(page:ft.Page, control: ft.Control ) -> None:
    page.controls.clear()
    page.add(control)
    page.update()


def show_login(page:ft.Page, state:dict) -> None:  # controls
    state["user_email"] = None
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    set_content(page, build_login_view(page, state))

def show_signup(page:ft.Page, state:dict) -> None:  # controls
    state["user_email"] = None
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    set_content(page, build_signup_view(page, state))

# connect to the backend

async def api_request(method: str, path: str, **kwargs):
    url = f"{API_BASE_URL}{path}"
    try:
        async with httpx.AsyncClient(timeout= 8.0) as client:
            response = await client.request(method, url, **kwargs)

    except httpx.ConnectError as exc:
        raise Exception(f"Could not connect to the backend") from exc
    except httpx.TimeoutException as exc:
        raise Exception("The backend took too long to respond") from exc
    except httpx.RequestError as exc:
        raise Exception(f"Network error calling {url}: {exc}") from exc

    if response.status_code >= 400:
        try:
            detail = response.json().get ( "detail", response.text)
        except ValueError:
            detail = response.text

        if isinstance(detail,list):
           detail = ";".join(str(item.get("msg", item))for item in detail)
        raise Exception(str(detail))

    return response.json()

async def api_login(email:str, password:str) -> str:
    data = await api_request("POST", "/auth/login", json = {"email": email, "password": password})
    return data["email"]


async def api_register(email:str, password:str) -> str:
    data = await api_request("POST", "/auth/register", json = {"email": email, "password": password})
    return data["email"]



# contact list screen
RELATIONSHIPS = ["All", "Family", "Friend", "Partner", "Colleague", "Favourites"]

RELATIONSHIP_STYLE = {
    "Family":    (ft.Icons.FAMILY_RESTROOM_ROUNDED, ft.Colors.PURPLE_400),
    "Friend":    (ft.Icons.PEOPLE_ROUNDED,          ft.Colors.GREEN_700),
    "Partner":   (ft.Icons.FAVORITE_ROUNDED,        ft.Colors.RED_400),
    "Colleague": (ft.Icons.WORK_ROUNDED,            ft.Colors.BLUE_700),
}

DEFAULT_ICON = ft.Icons.PERSON_ROUNDED
DEFAULT_COLOR = ft.Colors.GREY_600

def style_for(relationship: str) -> tuple:
    return RELATIONSHIP_STYLE.get(relationship, (DEFAULT_ICON, DEFAULT_COLOR))

def build_relationship_chips(page: ft.Page, state: dict, active: str) -> ft.Row:
    chips = []
    for relationship in RELATIONSHIPS:
        chips.append(
            ft.Chip(
                label=ft.Text(relationship),
                data=relationship,
                selected=(relationship == active),
                leading=ft.Icon(ft.Icons.STAR_ROUNDED, size=16) if relationship == "Favourites" else None,
                on_select= lambda e, relationship = relationship: page.run_task(show_contacts, page, state, relationship),
            )
        )
    return ft.Row(chips,wrap = True, spacing = 8, run_spacing= 8,)

#Contact detail screen 
#user can add and remove a contact
async def api_favourite_contact(contact_id: str) -> dict:
    return await api_request("POST", f"/contacts/{contact_id}/favourite")


async def api_unfavourite_contact(contact_id: str) -> dict:
    return await api_request("DELETE", f"/contacts/{contact_id}/favourite")


def build_contact_detail_view(page: ft.Page, state:dict, contact: dict) -> ft.Control:
    icon, color = style_for(contact["relationship"])

    favourite_button = ft.IconButton(
        icon=ft.Icons.STAR_ROUNDED if contact["is_favourite"] else ft.Icons.STAR_BORDER_ROUNDED,
        icon_color=ft.Colors.AMBER_700 if contact["is_favourite"] else ft.Colors.GREY_500,
        tooltip="Remove from favourites" if contact["is_favourite"] else "Add to favourites",
    )

    async def handle_toggle_favourite(e: ft.ControlEvent) -> None:
        favourite_button.disabled = True
        page.update()

        try:
            if contact["is_favourite"]:
                updated = await api_unfavourite_contact(contact["id"])
            else:
                updated = await api_favourite_contact(contact["id"])

        except Exception as ex:
            page.show_dialog(ft.SnackBar(ft.Text(f"Couldn't update favourite status: {ex}")))
            favourite_button.disabled = False
            page.update()
            return

        contact["is_favourite"] = updated["is_favourite"]
        favourite_button.icon = (
            ft.Icons.STAR_ROUNDED if contact["is_favourite"] else ft.Icons.STAR_BORDER_ROUNDED
        )
        favourite_button.icon_color = (
            ft.Colors.AMBER_700 if contact["is_favourite"] else ft.Colors.GREY_500
        )
        favourite_button.tooltip = (
            "Remove from favourites" if contact["is_favourite"] else "Add to favourites"
        )
        favourite_button.disabled = False
        page.update()

    favourite_button.on_click = lambda e: page.run_task(handle_toggle_favourite, e)

    def info_row(icon_name: str, text: str) -> ft.Control:
        return ft.Row(
            controls=[
                ft.Icon(icon_name, size=17, color=ft.Colors.GREY_600),
                ft.Text(text, size=14, color=ft.Colors.GREY_800),
            ],
            spacing=8,
        )

    return ft.Container(
        expand=True,
        padding=ft.Padding(left=18, right=18, top=20, bottom=10),
        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.IconButton(
                            icon=ft.Icons.ARROW_BACK_ROUNDED,
                            on_click=lambda e: page.run_task (show_contacts, page, state),
                        ),
                        ft.Container(expand=True),
                        favourite_button,
                    ],
                ),
                ft.Container(
                    content=ft.Icon(icon, color=color, size=40),
                    bgcolor=ft.Colors.with_opacity(0.12, color),
                    border_radius=14,
                    padding=16,
                ),
                ft.Container(height=10),
                ft.Container(
                    content=ft.Text(
                        contact["relationship"],
                        size=12,
                        weight=ft.FontWeight.BOLD,
                        color=color,
                    ),
                    bgcolor=ft.Colors.with_opacity(0.12, color),
                    border_radius=20,
                    padding=ft.Padding(left=12, right=12, top=4, bottom=4),
                ),
                ft.Container(height=8),
                ft.Text(contact["name"], size=24, weight=ft.FontWeight.BOLD),
                ft.Container(height=6),
                info_row(ft.Icons.PHONE_ROUNDED, contact["phone_number"]),
                info_row(ft.Icons.PEOPLE_ROUNDED, contact["relationship"]),
                ft.Divider(height=28),
                ft.Text("About this contact", size=15, weight=ft.FontWeight.BOLD),
                ft.Container(height=4),
                ft.Text(
                    "Favourite contacts are alerted first."
                    if contact["is_favourite"]
                    else "Mark this contact as a favourite to alert them first.",
                    size=14,
                    color=ft.Colors.GREY_800,
                ),
            ],
            scroll=ft.ScrollMode.AUTO,
            expand=True,
        ),
    )
    
    
    #Wire up contact screens 
    # API calls 
    
# Small helper views (loading, error, empty) 

async def api_get_contacts(relationship: str | None = None, favourites_only: bool = False) -> list:
    params = {}
    if relationship:
        params["relationship"] = relationship
    if favourites_only:
        params["is_favourite"] = "true"
    return await api_request("GET", "/contacts", params=params)
    
    
def build_loading_state() -> ft.Control:
        return ft.Container(
            content=ft.ProgressRing(),
            alignment=ft.Alignment(0, 0),
            expand=True,
        )
    
    
def build_error_state(page: ft.Page, state: dict, message: str, active_relationship: str) -> ft.Control:
        return ft.Column(
            controls=[
                ft.Icon(ft.Icons.ERROR_OUTLINE_ROUNDED, size=40, color=ft.Colors.RED_400),
                ft.Text("Something went wrong", size=16, weight=ft.FontWeight.BOLD),
                ft.Text(message, size=12, color=ft.Colors.GREY_600),
                ft.Button(
                    content="Try again",
                    on_click=lambda e: page.run_task(show_contacts, page, state, active_relationship),
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            expand=True,
        )
    
    
def build_empty_state() -> ft.Control:
        return ft.Column(
            controls=[
                ft.Icon(ft.Icons.PERSON_OFF_OUTLINED, size=40, color=ft.Colors.GREY_500),
                ft.Text("No contacts found", size=16, weight=ft.FontWeight.BOLD),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            expand=True,
        )

# ---- One contact card in the list ----

def build_contact_card(page: ft.Page, state: dict, contact: dict, active_relationship: str) -> ft.Control:
    icon, color = style_for(contact["relationship"])
    return ft.Container(
        content=ft.ListTile(
            leading=ft.Icon(icon, color=color),
            title=ft.Text(contact["name"], weight=ft.FontWeight.BOLD),
            subtitle=ft.Text(contact["relationship"]),
            trailing=ft.Icon(
                ft.Icons.STAR_ROUNDED if contact["is_favourite"] else ft.Icons.STAR_BORDER_ROUNDED,
                color=ft.Colors.AMBER_700 if contact["is_favourite"] else ft.Colors.GREY_400,
            ),
            on_click=lambda e: show_contact_detail(page, state, contact),
        ),
        bgcolor=ft.Colors.with_opacity(0.06, color),
        border_radius=12,
    )


# ---- The screen frame: title, logout, chips, content ----

def build_contacts_shell(state: dict, chips: ft.Control, content_area: ft.Control, on_logout) -> ft.Control:
    return ft.Container(
        expand=True,
        padding=ft.Padding(left=16, right=16, top=16, bottom=8),
        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Text("My Contacts", size=24, weight=ft.FontWeight.BOLD, expand=True),
                        ft.IconButton(icon=ft.Icons.LOGOUT_ROUNDED, tooltip="Log out", on_click=on_logout),
                    ],
                ),
                chips,
                content_area,
            ],
            expand=True,
        ),
    )


# ---- The main contact list screen ----

async def show_contacts(page: ft.Page, state: dict, active_relationship: str = "All") -> None:
    page.vertical_alignment = ft.MainAxisAlignment.START

    content_area = ft.Container(expand=True, content=build_loading_state())
    chips = build_relationship_chips(page, state, active_relationship)
    set_content(
        page,
        build_contacts_shell(state, chips, content_area, on_logout=lambda e: show_login(page, state)),
    )

    relationship = None if active_relationship in ("All", "Favourites") else active_relationship
    favourites_only = active_relationship == "Favourites"

    try:
        contacts = await api_get_contacts(relationship=relationship, favourites_only=favourites_only)
    except Exception as ex:
        content_area.content = build_error_state(page, state, str(ex), active_relationship)
        page.update()
        return

    if not contacts:
        content_area.content = build_empty_state()
    else:
        content_area.content = ft.ListView(
            controls=[build_contact_card(page, state, c, active_relationship) for c in contacts],
            spacing=10,
            expand=True,
            padding=ft.Padding(top=6),
        )

    page.update()


# ---- The detail screen ----

def show_contact_detail(page: ft.Page, state: dict, contact: dict) -> None:
    page.vertical_alignment = ft.MainAxisAlignment.START
    set_content(page, build_contact_detail_view(page, state, contact))

def main(page: ft.Page) -> None:
    configure_page(page)
    state = {"user_email": None}
    show_login(page, state)

ft.run(main)