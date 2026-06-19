import flet

def main(page: flet.Page):
    page.title = "Quantity Converter"
    page.window.width = 320
    page.window.height = 580
    page.window.resizable = False
    page.vertical_alignment = flet.MainAxisAlignment.CENTER


    input_field = flet.TextField(
        label="Enter the value",
        width=280,
        keyboard_type=flet.KeyboardType.NUMBER,
        autofocus=True,
        error_text=None
    )

    unit_selector = flet.Dropdown(
        label="Select the unit of measurement",
        options=[
            flet.dropdown.Option('Days'),
            flet.dropdown.Option('Hours'),
            flet.dropdown.Option('Minutes'),
            flet.dropdown.Option('Seconds'),
        ],
        value='Days',
        width=280
    )

    result_fields = {
        'Hours': flet.Text('0', size=16),
        'Minutes': flet.Text('0', size=16),
        'Seconds': flet.Text('0', size=16),
        'Milliseconds': flet.Text('0', size=16),
        'Weeks': flet.Text('0', size=16),
    }

    def convert(e):
        try:
            number = float(input_field.value)
            unit = unit_selector.value

            if unit == 'Days':
                hours = number * 24
                minutes = hours * 60
                seconds = minutes * 60
                milliseconds = seconds * 1000
                weeks = number / 7
            elif unit == 'Hours':
                hours = number
                minutes = hours * 60
                seconds = minutes * 60
                milliseconds = seconds * 1000
                weeks = number / (24 * 7)
                number = hours / 24
            elif unit == 'Minutes':
                minutes = number
                hours = minutes / 60
                seconds = minutes * 60
                milliseconds = seconds * 1000
                weeks = hours / (24 * 7)
                number = hours / 24
            elif unit == 'Seconds':
                seconds = number
                minutes = seconds / 60
                hours = minutes / 60
                milliseconds = seconds * 1000
                weeks = hours / (24 * 7)
                number = hours / 24

            result_fields['Hours'].value = f"{hours:.2f}"
            result_fields['Minutes'].value = f"{minutes:.2f}"
            result_fields['Seconds'].value = f"{seconds:.2f}"
            result_fields['Milliseconds'].value = f"{milliseconds:.2f}"
            result_fields['Weeks'].value = f"{weeks:.2f}"
            input_field.error_text = ""

        except ValueError:
            input_field.error_text = "Enter the correct number!"
            for key in result_fields:
                result_fields[key].value = '0'
        finally:
            page.update()

    def reset(e):
        input_field.value = ""
        input_field.error_text = None
        for key in result_fields:
            result_fields[key].value = '0'
        
        page.update()

    page.add(
        flet.Column(
            [
                unit_selector,
                input_field,
                flet.ElevatedButton('Convert', on_click=convert),
                flet.ElevatedButton('Reset', on_click=reset),
                flet.Divider(),
                flet.Column(
                    [
                        flet.Row([flet.Text(f"{key}: ", size=14), result_fields[key]])
                        for key in result_fields
                    ],
                    spacing=5
                )
            ],
            alignment=flet.MainAxisAlignment.CENTER,
            spacing=15
        )
    )


if __name__ == "__main__":
    flet.app(target=main)
# flet.app(target=main, view=flet.AppView.WEB_BROWSER)

# python 01_flet_window.py
# .venv/bin/python /Users/samy_yusuf/Python_Developer/05_graphic_flet/03_convertApp.py


