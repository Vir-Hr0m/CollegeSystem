import flet as ft
import flet_datatable2 as fdt
from py.load import (
    show_students,
    add_student,
    delete_student,
    add_grade,
    average_grade,
    student_rating,
    group_statistics,
    load_grades,
    delete_grade
)


def main(page:ft.Page):
    page.title='College System'

    def update():
        grades = load_grades()
        data = show_students()
        rate = student_rating()
        for row in data:
            student_id = row[0]
            marks = [g[1] for g in grades if g[0] == student_id]
            row.append(', '.join(map(str, marks)) or 'Оценок нет')
            row.append(average_grade(student_id))
            place = next((n for n, r in enumerate(rate, 1) if r[0] == student_id), 0)
            row.append(place)
        return data

    data=update()

    dial=ft.AlertDialog()
    con=[]

    def student_add(e):
        con.clear()
        def close(e):
            dial.open=False
            page.update()
        def add(e):
            nonlocal data
            name.error = None
            age.error = None

            if not name.value.strip():
                name.error = 'Вы не ввели значение'
            elif not age.value:
                age.error = 'Вы не ввели значение'
            elif not age.value.isdecimal():
                age.error = 'Возраст должен быть числом'

            if name.error or age.error:
                tick.color = ft.Colors.RED
            else:
                new_id = max((int(s[0]) for s in data), default=-1) + 1
                check = add_student(new_id, name.value.strip(), int(age.value))
                if check[0]:
                    tick.color = ft.Colors.GREEN
                    data = update()
                    table.rows = get_rows(data)
                else:
                    tick.color = ft.Colors.RED
            page.update()
        dial.title='Добавить студента'
        name=ft.TextField(label='Введите имя')
        age=ft.TextField(label='Введите возвраст',keyboard_type=ft.KeyboardType.NUMBER)
        tick=ft.Icon(ft.Icons.CIRCLE,color=ft.Colors.GREY_400)
        dial.content=ft.Container(
            height=300,
            content=ft.Column(
                controls=[
                    name,
                    age,
                    ft.Row(
                        controls=[
                            ft.TextButton('Добавить',on_click=add),
                            tick
                        ]
                    )
                ]
            )
        )
        dial.actions=[ft.IconButton(icon=ft.Icons.CLOSE,on_click=close)]
        if dial not in page.overlay:
            page.overlay.append(dial)
        dial.open=True
        page.update()

    def search_student(e):
        con.clear()
        def close(e):
            dial.open=False
            page.update()
        def change(e):
            con.clear()
            for i in data:
                if find.value!='':
                    try:
                        find_id = int(find.value)
                        if find_id==i[0]:
                            con.append(ft.TextButton(
                                f'ID: {i[0]}, ФИО: {i[1]}.',
                                on_click=lambda e, sid=i[0]: open_grades(sid),
                            ))
                    except ValueError:
                        if find.value.lower() in i[1].lower():
                            con.append(ft.TextButton(
                                f'ID: {i[0]}, ФИО: {i[1]}.',
                                on_click=lambda e, sid=i[0]: open_grades(sid),
                            ))
            page.update()
        find=ft.TextField(label='Введите имя или id',autofocus=True,on_change=change)
        dial.title=find
        dial.content=ft.Container(
            height=600,
            content=ft.Column(con,scroll=ft.ScrollMode.AUTO)
        )
        dial.actions=[ft.IconButton(icon=ft.Icons.CLOSE,on_click=close)]
        if dial not in page.overlay:
            page.overlay.append(dial)
        dial.open=True
        page.update()

    def open_grades(student_id):
        def close(e):
            dial.open = False
            page.update()

        def current_grades():
            marks = [str(g[1]) for g in load_grades() if g[0] == student_id]
            return ', '.join(marks) or 'Оценок нет'

        def add_point(e):
            nonlocal data
            value = field.value.strip()
            if int(value)<0 and int(value)>0:
                field.error = '0-100'
            else:
                check = add_grade(student_id, int(value))
                if check[0]:
                    field.error = None
                    field.value = ''
                    grades_text.value = current_grades()
                    data = update()
                    table.rows = get_rows(data)
                else:
                    field.error = 'Ошибка'
            page.update()

        def delete(e):
            nonlocal data
            delete_student(student_id)
            for i in load_grades():
                if i[0]==student_id:
                    delete_grade(student_id,i[1])
            data=update()
            table.rows=get_rows(data)
            dial.open=False
            page.update()

        name = next(s[1] for s in data if s[0] == student_id)
        grades_text = ft.Text(current_grades())
        field = ft.TextField(
            width=80,
            dense=True,
            keyboard_type=ft.KeyboardType.NUMBER,
            on_submit=add_point,
        )

        dial.title = ft.Text(name)
        dial.content = ft.Column(
            tight=True,
            controls=[
                grades_text,
                ft.Row([field, ft.IconButton(icon=ft.Icons.ADD, on_click=add_point)]),
                ft.TextButton('Удалить студента',on_click=delete)
            ],
        )
        dial.actions = [ft.IconButton(icon=ft.Icons.CLOSE, on_click=close)]
        if dial not in page.overlay:
            page.overlay.append(dial)
        dial.open = True
        page.update()

    def get_rows(rows_data):
        return [
            ft.DataRow(
                cells=[
                    ft.DataCell(
                        ft.Text(str(row[0])),
                        on_tap=lambda e, sid=row[0]: open_grades(sid)
                    ),
                    ft.DataCell(
                        ft.Text(str(row[1])),
                        on_tap=lambda e, sid=row[0]: open_grades(sid)
                    ),
                    ft.DataCell(
                        ft.Text(str(row[2])),
                        on_tap=lambda e, sid=row[0]: open_grades(sid)
                    ),
                    ft.DataCell(
                        ft.Text(str(row[3])),
                        on_tap=lambda e, sid=row[0]: open_grades(sid)
                    ),
                    ft.DataCell(
                        ft.Text(str(round(row[4]))),
                        on_tap=lambda e, sid=row[0]: open_grades(sid)
                    ),
                    ft.DataCell(
                        ft.Text(str(row[5])),
                        on_tap=lambda e, sid=row[0]: open_grades(sid)
                    ),
                ]
            )
            for row in rows_data
        ]

    def sort(e: ft.DataColumnSortEvent):
        data.sort(key=lambda x:x[e.column_index], reverse=not e.ascending)
        table.sort_column_index=e.column_index
        table.sort_ascending=e.ascending
        table.rows = get_rows(data)
        table.update()

    table = fdt.DataTable2(
        expand=True,
        sort_column_index=0,
        sort_ascending=True,
        vertical_lines=ft.BorderSide(1,ft.Colors.GREY_900),
        border=ft.Border.all(1,ft.Colors.GREY_800),
        columns=[
            fdt.DataColumn2(ft.Text('ID'),on_sort=sort,fixed_width=70),
            fdt.DataColumn2(ft.Text('ФИО'),on_sort=sort,fixed_width=300),
            fdt.DataColumn2(ft.Text('Возраст'),fixed_width=150),
            fdt.DataColumn2(ft.Text('Оценки')),
            fdt.DataColumn2(ft.Text('Ср. оценка'),fixed_width=150),
            fdt.DataColumn2(ft.Text('Рейтинг'),on_sort=sort,fixed_width=150)
        ],
        rows=get_rows(data)
    )

    page.add(
        ft.Column(
            expand=True,
            controls=[
                ft.Row(
                    controls=[
                        ft.TextButton('Добавить студента',on_click=student_add),
                        ft.Text(value=(f'Всего студентов: {group_statistics()['total']}. Средняя оценка: {group_statistics()['average']}')),
                        ft.TextButton('Поиск студента',on_click=search_student),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                ),
                ft.Divider(),
                table
            ]
        )
    )

if __name__ == "__main__":
    ft.run(main)
