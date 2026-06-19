import flet
# from flet import Page, IconButton, Row, TextField, icons, ThemeMode

def main(page: flet.Page):
    page.title = "Income tracker"
    page.window.width = 400
    page.window.height = 600
    page.window.resizable = False

    operations = []


    def add_operations_dialog(e):
        def save_operation(e):
            description = description_field.value
            amount = amount_field.value

            if description and amount:
                try: 
                    operations.append({'description': description, 'amount': float(amount)})
                    refresh_operation()
                    page.close(dialog)
                except ValueError as ex:
                    print(f"Error: {ex}")
                    # description.error_text = "Enter the correct number!"
            

        description_field = flet.TextField(label='Description')
        amount_field = flet.TextField(label='Amount', keyboard_type=flet.KeyboardType.NUMBER)

        dialog = flet.AlertDialog(
            title=flet.Text("Add New Operation"),
            content = flet.Column([
                description_field,
                amount_field
            ]),
            actions=[
                flet.TextButton('Save', on_click=save_operation),
                flet.TextButton('Cancel', on_click=lambda e: page.close(dialog))
            ]
        )
        page.open(dialog)


    def refresh_operation():
        operations_list.controls.clear()
        total_balance = sum(op['amount'] for op in operations)
        balance_text.value = f"Total Balance: $ {total_balance:.2f}"

        for op in operations[-10:]:
            operations_list.controls.append(
                flet.ListTile(
                    title=flet.Text(op['description']),
                    trailing=flet.Text(f"$ {op['amount']:.2f}")
                )
                # flet.Row([
                #     flet.Text(op['description'], expand=1), # description of the operation
                #     flet.Text(f"$ {op['amount']:.2f}", text_align='right') # Sum
                # ])
            )
        page.update()


    def toggle_theme(e):
        page.theme_mode = (
            flet.ThemeMode.DARK
            if page.theme_mode == flet.ThemeMode.LIGHT
            else flet.ThemeMode.LIGHT
        )
        page.update()
        # theme_mode = 'dark' if page.theme_mode == 'light' else 'ligth'
        # page.theme_mode = theme_mode
        # page.update()


    def show_statistics(e):
        total_income = sum(op['amount'] for op in operations if op['amount'] > 0)
        total_expenses = sum(op['amount'] for op in operations if op['amount'] < 0)

        stats_dialog = flet.AlertDialog(
            title=flet.Text('Statistics'),
            content=flet.Column([
                flet.Text(f"Total income: $ {total_income:.2f}"),
                flet.Text(f"Total expenses: $ {total_expenses:.2f}"),
                flet.Text(f"Net Balance: $ {total_income + total_expenses:.2f}")
            ]),
            actions=[
                flet.TextButton('Close', on_click=lambda e: page.close(stats_dialog))
            ]
        )
        page.open(stats_dialog)


    operations_list = flet.ListView()
    balance_text = flet.Text("Total Balance: $ 0.00", size=16, weight='bold')

    add_button = flet.FloatingActionButton(
        icon=flet.Icons.ADD,
        on_click=add_operations_dialog
    )
    settings_button = flet.IconButton(
        icon=flet.Icons.SETTINGS, #WB_SUNNY
        tooltip='Settings',
        on_click=toggle_theme
    )

    stats_button = flet.IconButton(
        icon=flet.Icons.INSERT_CHART,
        tooltip="View Statisctics",
        on_click=show_statistics
    )

    # so that the button is displayed at the bottom from the right
    page.floating_action_button = add_button
    
    page.add(
        flet.Column([
            flet.Row([
                flet.Text("Recent Operations", size=20, weight='bold'),
                settings_button,
                stats_button
            ]),
            balance_text,
            operations_list
        ]),
        # add_button #this is a line from the author's examples
    )


    

if __name__ == "__main__":
    flet.app(target=main)
    
# if __name__ == "__main__":
#     flet.app(target=main, view=flet.AppView.WEB_BROWSER)

# pip3 install pyinstaller # To save data
# flet pack <name_of_App_file>
# flet pack 04_income_tracker_app.py
