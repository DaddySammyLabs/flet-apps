import flet
from flet import IconButton, Page, Row, TextField, Icons, alignment, Container, Column

def main(page: Page):
    page.title = "Flet кнопка внизу справа"
    # page.window.width = 320
    # page.window.height = 500
    # page.window.resizable = False
    page.vertical_alignment = "end" # Выравнивание по вертикали - низ

    # Создаем кнопки
    buttons = [
        IconButton(Icons.FAVORITE, tooltip="Like"),
        IconButton(Icons.SHARE, tooltip="Share"),
        IconButton(Icons.QUEUE_MUSIC, tooltip="Play"),
    ]

    # Создаем контейнер для размещения кнопки внизу справа
    container = Container(
        content=Row(controls=buttons, alignment="end"),
        alignment=alignment.bottom_right,
        width=page.width, # Ширина контейнера
        height=page.height # Высота контейнера
    )

    page.add(container)

if __name__ == "__main__":
    flet.app(target=main)
