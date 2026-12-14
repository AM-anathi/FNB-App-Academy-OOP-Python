import flet as ft
# using flet 
# felt is a python framework that lets one bulid real,interactive user interfaces for mobile,webe and desktop
# main(page) function where: page is object representing the single application window or screen 
# ft.app(target=main) launches the app, calls the function and passes it the page 
#flet app stay running and wait for the user to interact with it 
# every visible UI element is called a control.
#controls are added to the page with page.ad(control1,control2,..) and flet renders them 
# page.update() tells Flet to redra the page to reflect any changes that have been made to a control's properties 
# ft.Row(control=[..]), ft.Column(control=[...])


# linking the rest password 
from components.rest_password import rest_password

def login_page(page: ft.Page)-> ft.View :
    page.title = "Login Page"

    available_width = page.width or 400
    available_height = page.height or 800
    compact_layout = available_height < 440
    card_width = min(available_width * 0.9, 400)
    card_height = min(
        available_height * (0.98 if compact_layout else 0.95),
        800,
    )
    card_padding = 8 if compact_layout else 32
    content_width = card_width - (card_padding * 2)
    field_width = max(100, content_width - 32)
    title_padding = (
        ft.Padding(0, 0, 0, 4)
        if compact_layout
        else ft.Padding(0, 8, 0, 16)
    )

  #creating a pop message for when the user forgets their password 
    
    def on_forgot_password(e):
        page.show_dialog(rest_password(page)) # connecting to the diaglog page 

    #what the page to be more interactive
    username = ft.TextField(
        hint_text="Username",
        text_style=ft.TextStyle(color=ft.Colors.PURPLE),
        helper_style=ft.TextStyle(color=ft.Colors.RED),
        width=field_width,
        height=44 if compact_layout else 56,
        border=ft.OutlineInputBorder(
            border_radius=ft.BorderRadius.all(10),
            side=ft.BorderSide(color=ft.Colors.PURPLE),
        ),
        focused_border_color=ft.Colors.PURPLE,
        content_padding=ft.Padding.all(10),
    )

    password = ft.TextField(
        hint_text="Password",
        password=True,
        #this shows the icon that reveals the password
        can_reveal_password=True,
        text_style=ft.TextStyle(color=ft.Colors.PURPLE),
        helper_style=ft.TextStyle(color=ft.Colors.RED),
        width=field_width,
        height=44 if compact_layout else 56,
        border=ft.OutlineInputBorder(
            border_radius=ft.BorderRadius.all(10),
            side=ft.BorderSide(color=ft.Colors.PURPLE),
        ),
        focused_border_color=ft.Colors.PURPLE,
        content_padding=ft.Padding.all(10),
    )

    error_message = ft.Text(
        "Invalid username or password",
        size=15,
        weight=ft.FontWeight.BOLD,
        color=ft.Colors.RED,
        #we wont see it but its there, only visible when details are incorrect
        visible=False,
    )
    user = {
       "username": "user1",
       "password": "pass1"
    }
 
    def login_click(e):  # event handler
        #check username is not empty 
        if not username.value:
            username.helper = "Username cannot be left empty"
            username.update()
            return
        else:
            username.helper = None #nothing will show 
            username.update()
        
        if not password.value:
            password.helper = "Password cannot be left empty"
            password.update()
            return
        else:
            password.helper = None #nothing will show 
            password.update()

        if  username.value == user["username"] and password.value == user["password"]:
            error_message.visible = False
            error_message.update()
            print("Welcome back!")
        else:
            error_message.visible = True
            error_message.update()
            
  #creating the gesture function 
        
    def test_click(e):
        print("Hello")            

    body = ft.Container(
        expand=True,
        bgcolor=ft.Colors.PURPLE,
        alignment=ft.Alignment.CENTER,
        content=ft.Container(
            height=card_height,
            width=card_width,
            bgcolor=ft.Colors.WHITE,
            border_radius=ft.BorderRadius.all(20),
            # the spaces inside
            padding=ft.Padding.all(card_padding),
            content=ft.Column(
                # we want everything inside the column to be in the center
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                scroll=ft.ScrollMode.AUTO,
                spacing=2 if compact_layout else 6,
                # the list of the attributes of the login page
                controls=[
                    # login text
                    ft.Container(
                        padding=title_padding,
                        content=ft.Text(
                            "Login",
                            size=30 if compact_layout else 40,
                            weight=ft.FontWeight.BOLD,
                            color=ft.Colors.PURPLE,
                        ),
                    ),
                    # username, we want to put an icon
                    ft.Row(
                        spacing=8,
                        controls=[
                            ft.Icon(
                                icon=ft.Icons.PERSON,
                                color=ft.Colors.PURPLE,
                            ),
                            username,
                        ],
                    ),
                    # collecting information
                    # Password
                    ft.Row(
                        spacing=8,
                        controls=[
                            ft.Icon(
                                icon=ft.Icons.LOCK,
                                color=ft.Colors.PURPLE,
                            ),
                            password,
                        ],
                    ),
                    # Remeber me when l forget password
                    ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        width=content_width,
                        spacing=8,
                        controls=[
                            ft.Checkbox(
                                label="Keep me logged in",
                                label_style=ft.TextStyle(color=ft.Colors.PURPLE),
                            ),
                            ft.GestureDetector (
                                on_tap = on_forgot_password,
                               # forgot password                           
                                content = ft.Text(                           
                                    "Forgot password:",
                                    style=ft.TextStyle(color=ft.Colors.BLUE)
                                ) 
                            ),    
                        ],
                    ),
                    #Error message
                    error_message,
                    # Login button
                    ft.Container(
                        padding=ft.Padding(
                            0, 4 if compact_layout else 12, 0, 0
                        ),
                        content=ft.Button(
                            content="Login",
                            bgcolor=ft.Colors.PURPLE,
                            color=ft.Colors.WHITE,
                            width=min(content_width, 320),
                            height=44 if compact_layout else 50,
                            #calls the functions
                            on_click=login_click,
                        ),
                    ),
                    # Sign up link
                    ft.Container(
                        padding=ft.Padding(
                            0, 4 if compact_layout else 12, 0, 0
                        ),
                        alignment=ft.Alignment.CENTER,
                        content=ft.Row(
                            alignment=ft.MainAxisAlignment.CENTER,
                            spacing=8,
                            controls=[
                                ft.Text(
                                    "Don't have an account?",
                                    size=15,
                                    color=ft.Colors.BLUE,
                                ),
                                      #want the button to be clickable
                                ft.GestureDetector(
                                    on_tap = test_click,                                 
                                    content =  ft.Text(
                                      "Sign up",
                                       size=15,
                                       weight=ft.FontWeight.BOLD,  #add bold to make link pop
                                      color=ft.Colors.BLUE,
                                      ),
                                 ),                                      
                            ],
                        ),
                    ),
                ],
            ),
        ),
    )

    return body 