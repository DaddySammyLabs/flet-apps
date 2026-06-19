import flet

def main(page: flet.Page):
    page.title = "Flet App"
    page.theme_mode = 'dark'
    page.vertical_alignment = flet.MainAxisAlignment.CENTER

    page.add(
        flet.Row(
            [
                flet.IconButton(flet.Icons.HOME),
                flet.Icon(flet.Icons.BACK_HAND)
            ],
            alignment=flet.MainAxisAlignment.CENTER
        ),
        flet.Row(
            [
                flet.Text('Info'),
                flet.TextField(value='0', width=150, text_align=flet.TextAlign.CENTER)
            ],
            alignment=flet.MainAxisAlignment.CENTER
        )
        
    )


flet.app(target=main)

# python 01_flet_window.py
# .venv/bin/python /Users/samy_yusuf/Python_Developer/05_graphic_flet/01_flet_window.py


""" # flet framework
import flet

def main(page: flet.Page):
    page.title = "Flet App"
    page.theme_mode = 'dark'
    page.vertical_alignment = flet.MainAxisAlignment.CENTER

flet.app(target=main)

"""
