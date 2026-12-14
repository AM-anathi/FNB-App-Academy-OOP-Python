import flet as ft


def main(page: ft.Page):
    page.title = "Hello Greeting"

    name = ""

    def save_name(e):
        nonlocal name
        name = e.control.value

    async def continue_to_greeting():
        if not name.strip():
            page.show_dialog(
                ft.AlertDialog(
                    title=ft.Text("Name required"),
                    content=ft.Text("Please enter your name to continue."),
                    actions=[
                        ft.TextButton(
                            content="OK",
                            on_click=lambda: page.pop_dialog(),
                        )
                    ],
                )
            )
            return

        await page.push_route("/greeting")

    async def go_back():
        await page.push_route("/")

    def home_view():
        return ft.View(
            route="/",
            controls=[
                ft.SafeArea(
                    expand=True,
                    content=ft.Column(
                        spacing=16,
                        controls=[
                            ft.Text(
                                "Welcome",
                                size=32,
                                weight=ft.FontWeight.BOLD,
                            ),
                            ft.TextField(
                                label="Your name",
                                value=name,
                                on_change=save_name,
                            ),
                            ft.Button(
                                content="Continue",
                                on_click=continue_to_greeting,
                            ),
                        ],
                    ),
                )
            ],
        )

    def greeting_view():
        return ft.View(
            route="/greeting",
            controls=[
                ft.SafeArea(
                    expand=True,
                    content=ft.Column(
                        spacing=16,
                        controls=[
                            ft.Text(f"Hello, {name.strip()}!", size=28),
                            ft.Button(content="Back", on_click=go_back),
                        ],
                    ),
                )
            ],
        )

    def show_current_view():
        page.views.clear()
        if page.route == "/greeting":
            page.views.append(greeting_view())
        else:
            page.views.append(home_view())
        page.update()

    def route_changed():
        show_current_view()

    page.on_route_change = route_changed
    page.views.append(home_view())
    page.update()


ft.run(main)
