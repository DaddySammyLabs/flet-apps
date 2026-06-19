import flet
from flet import FloatingActionButton, Icons, Page, Row

def main(page: Page):
    page.title = "FloatingActionButton Example"

    def button_clicked(e):
        print("Кнопка нажата!")

    add_button = FloatingActionButton(
                    icon=Icons.ADD, on_click=button_clicked, text="Добавить"
                    )

    page.floating_action_button = add_button
    page.add(
        Row(
            [
                add_button

            ],
            alignment="center"
        )
    )

if __name__ == "__main__":
    flet.app(target=main)
