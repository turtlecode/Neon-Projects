
import flet as ft
from pymongo import MongoClient
from bson.objectid import ObjectId

client = MongoClient("mongodb://localhost:27017/")
db = client["notes_db"]
collection = db["notes"]


def main(page: ft.Page):
    page.title = "Notes App"
    page.window_width = 500
    page.window_height = 700
    page.theme_mode = ft.ThemeMode.DARK

    title_input = ft.TextField(label="Title", width=400)
    content_input = ft.TextField(label="Content", multiline=True, 
                                 width=400)

    notes_column = ft.Column(scroll="auto")

    def add_note(e):
        if title_input.value and content_input.value:
            collection.insert_one({
                "title": title_input.value,
                "content": content_input.value
            })
            title_input.value = ""
            content_input.value = ""
            load_notes()

    def delete_note(note_id):
        collection.delete_one({"_id": ObjectId(note_id)})
        load_notes()

    def update_note(note_id, title, content):
        collection.update_one(
            {"_id": ObjectId(note_id)},
            {"$set": {"title": title, "content": content}}
        )
        load_notes()

    def load_notes():
        notes_column.controls.clear()

        for note in collection.find():
            note_id = str(note["_id"])

            title_field = ft.TextField(value=note["title"], width=200)
            content_field = ft.TextField(value=note["content"], width=200)

            note_card = ft.Card(
                content=ft.Container(
                    content=ft.Column([
                        title_field,
                        content_field,
                        ft.Row([
                            ft.IconButton(
                                icon=ft.Icons.SAVE,
                                on_click=lambda e,
                                  nid=note_id, 
                                  t=title_field, 
                                  c=content_field:
                                update_note(nid, t.value, c.value)
                            ),
                            ft.IconButton(
                                icon=ft.Icons.DELETE,
                                on_click=lambda e, nid=note_id: delete_note(nid)
                            )
                        ])
                    ]),
                    padding=10
                )
            )

            notes_column.controls.append(note_card)

        page.update()

    load_notes()

    page.add(
        ft.Column([
            ft.Text("📝 Notes App", size=24, weight="bold"),
            title_input,
            content_input,
            ft.Button("Add Note", on_click=add_note),
            ft.Divider(),
            notes_column
        ])
    )

ft.run(main)