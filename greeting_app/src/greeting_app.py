import flet as ft
#FNB practical activity 


def main(page: ft.Page):
    page.title = "Greeting App"

    name_field = ft.TextField(label="Your name", value="")
    greeting = ft.Text("")

    def greet():
        greeting.value = f"Hello, {name_field.value}!"
        page.update()

    page.add(
        ft.SafeArea(
            expand=True,
            content=ft.Column(
                spacing=16,
                controls=[
                    ft.Text("Greeting App", size=28),
                    name_field,
                    ft.Button(content="Greet Me", on_click=greet),
                    greeting,
                ],
            ),
        )
    )


ft.run(main)
