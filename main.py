import flet as ft
from db import main_db


def main(page: ft.Page):

    tasks_collumn = ft.Column()

    def add_to_db(name):
        task_id = main_db.add_new_task(name)
        return task_id

    def edit_db(task_id, new_value):
        main_db.edit_task(task_id, new_value)

    def delete_from_db(task_id):
        main_db.delete_task(task_id)

    def clear_completed(e):
        main_db.delete_completed()
        load_from_db()

    def add_task(task_id, task_text_value):

        def edit(e):
            edit_db(task_id, task_text.value)
            task_text.read_only = True
            page.update()

        def delete(e):
            delete_from_db(task_id)
            tasks_collumn.controls.remove(task_row)
            page.update()

        def to_edit(e):
            task_text.read_only = not task_text.read_only
            page.update()

        task_text = ft.TextField(
            value=task_text_value,
            expand=True,
            read_only=True,
            on_submit=edit
        )

        edit_button = ft.IconButton(icon=ft.Icons.EDIT, on_click=to_edit)
        save_button = ft.IconButton(icon=ft.Icons.SAVE, on_click=edit)
        delete_button = ft.IconButton(icon=ft.Icons.DELETE, on_click=delete)

        task_row = ft.Row([task_text, edit_button, save_button, delete_button])

        return task_row

    def add_new_task(e):
        if user_input.value:
            task_id = add_to_db(user_input.value)
            row = add_task(task_id, user_input.value)
            tasks_collumn.controls.append(row)
            user_input.value = ""
            page.update()

    def load_from_db():
        tasks_collumn.controls.clear()

        results = main_db.get_all_tasks()
        if results:
            for task_id, task, date, completed in results:
                row = add_task(task_id, task)
                tasks_collumn.controls.append(row)

        page.update()

    def filter_by(filter_value):
        tasks_collumn.controls.clear()

        results = main_db.get_tasks_by_filters(filter_value)
        if results:
            for task_id, task, date, completed in results:
                row = add_task(task_id, task)
                tasks_collumn.controls.append(row)

        page.update()

    user_input = ft.TextField(
        label="Новая задача",
        expand=True,
        on_submit=add_new_task
    )

    enter_button = ft.IconButton(
        icon=ft.Icons.ADD,
        on_click=add_new_task
    )

    filter_buttons = ft.Row(
        [
            ft.ElevatedButton(content="Все", on_click=lambda e: load_from_db()),
            ft.ElevatedButton(content="Незаконченные", on_click=lambda e: filter_by(0)),
            ft.ElevatedButton(content="В работе", on_click=lambda e: filter_by(1)),
        ],
        alignment=ft.MainAxisAlignment.SPACE_EVENLY,
    )

    clear_button = ft.ElevatedButton(
        content="Очистить выполненные",
        icon=ft.Icons.DELETE_SWEEP,
        on_click=clear_completed
)
    main_row = ft.Row([user_input, enter_button])

    page.add(
        main_row,
        filter_buttons,
        clear_button,
        tasks_collumn
    )

    load_from_db()


if __name__ == "__main__":
    main_db.create_tables()
    ft.run(main, view=ft.AppView.WEB_BROWSER)