import flet

def main(page: flet.Page):
    page.title = "Flet App"
    page.theme_mode = 'dark'
    page.vertical_alignment = flet.MainAxisAlignment.CENTER

    user_label = flet.Text('Info')
    user_text = flet.TextField(value='', width=150, text_align=flet.TextAlign.CENTER)

    def get_info(e): #event
        user_label.value = user_text.value
        page.update()

    page.add(
        flet.Row(
            [
                flet.IconButton(flet.Icons.HOME, on_click=get_info),
                flet.Icon(flet.Icons.BACK_HAND),
                flet.ElevatedButton(text='Click', on_click=get_info),
                flet.OutlinedButton(text='Click- Click', on_click=get_info),
                flet.Checkbox(label="Do you agree?", value=True, on_change=get_info)
            ],
            alignment=flet.MainAxisAlignment.CENTER
        ),
        flet.Row(
            [
                user_label, #flet.Text('Info', "#058D8F"),
                user_text #flet.TextField(value='', width=150, text_align=flet.TextAlign.CENTER)
            ],
            alignment=flet.MainAxisAlignment.CENTER
        )
        
    )


flet.app(target=main)
# flet.app(target=main, view=flet.AppView.WEB_BROWSER)

# python 01_flet_window.py
# .venv/bin/python /Users/samy_yusuf/Python_Developer/05_graphic_flet/02_flet_app.py


