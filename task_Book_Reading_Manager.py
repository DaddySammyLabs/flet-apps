import flet

def main(page: flet.Page):
    page.title = "Book Reading Manager"
    page.window.width = 320
    page.window.height = 580
    page.window.resizable = False

    book_author = flet.TextField(label="Author", width=280)
    book_title = flet.TextField(label="Title [book]",width=280)

    book_list = []


    def add_book(e):
        title = book_title.value
        author = book_author.value
        
        progress_slider = flet.Slider(
            value=0,
            min=0,
            max=100,
            divisions=10,
            label="{value}%",
            expand=True
        )

        container = flet.Container(
            content=flet.Column([
                flet.Text(f"📖{title} - {author}", size=16, weight=flet.FontWeight.BOLD),
                progress_slider
            ]),
            padding=10,
            border_radius=8,
            bgcolor=flet.Colors.GREY_800,
            margin=5
        )
    
        book_list.controls.append(container)
        book_title.value = ''
        book_author.value = ''
        page.update()

    add_button = flet.ElevatedButton("Add the book", on_click=add_book)
    book_list = flet.ListView(expand=True)

    page.add(
        flet.Column([
            flet.Text("📚Book Reading Manager", size=20, weight='bold'),
            book_title,
            book_author,
            add_button
        ],expand=True),
        book_list,
    )

if __name__ == "__main__":
    flet.app(target=main)
