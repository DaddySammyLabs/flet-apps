import flet
from flet import Page, IconButton, Row, TextField, Icons, ThemeMode


def main(page: Page):
    page.title = "Theme Switcher"
    page.window.width = 320
    page.window.height = 600
    page.window.resizable = False
    page.vertical_alignment = "center"

    txt_number = TextField(value="0", text_align="right", width=100)

    def minus_click(e):
        txt_number.value = str(int(txt_number.value) - 1)
        page.update()

    def plus_click(e):
        txt_number.value = str(int(txt_number.value) + 1)
        page.update()

    def change_theme_click(e):
        page.theme_mode = (
            ThemeMode.DARK
            if page.theme_mode == ThemeMode.LIGHT
            else ThemeMode.LIGHT
        )
        page.update()

    sunny_button = IconButton(
        Icons.WB_SUNNY, 
        on_click=change_theme_click, 
        tooltip="Change theme")

    page.floating_action_button = sunny_button

    page.add(
        Row(
            [
                IconButton(Icons.REMOVE, on_click=minus_click),
                txt_number,
                IconButton(Icons.ADD, on_click=plus_click),
            ],
            alignment="center",
        ),
        # IconButton(Icons.WB_SUNNY, on_click=change_theme_click, tooltip="Change theme")
    )


flet.app(target=main)