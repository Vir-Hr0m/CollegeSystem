import flet as ft
import flet_datatable2 as fdt
from py.load import (
    show_students,
    add_student,
    delete_student,
    find_student,
    add_grade,
    average_grade,
    student_rating,
    best_students,
    group_statistics,
    load_grades
)

print(show_students())
print(load_grades())
print(student_rating())

def main(page:ft.Page):
    page.title='College System'

    data=[]
    def update():
        grades=load_grades()
        data=show_students()
        rate=student_rating()
        for id,i in enumerate(data):
            grade=[]
            for m in grades:
                if i[0]==m[0]:
                    grade.append(m[2])
            data[id].append(', '.join(grade))
            data[id].append(average_grade(i[0]))
            n=0
            for i2 in rate:
                n+=1
                if i2[0]==i[0]:
                    data[id].append(n)

    update()

    dial=ft.AlertDialog()
    con=[]

    def student_add(e):
        pass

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
                            con.append(ft.TextButton(f'ID: {i[0]}, ФИО: {i[1]}.'))
                    except ValueError:
                        if find.value.lower() in i[1].lower():
                            con.append(ft.TextButton(f'ID: {i[0]}, ФИО: {i[1]}.'))
            page.update()
        find=ft.TextField(label='Введите имя или id',autofocus=True,on_change=change)
        dial.title=find
        dial.content=ft.Container(
            content=ft.Column(con,scroll=ft.ScrollMode.AUTO)
        )
        dial.actions=[ft.IconButton(icon=ft.Icons.CLOSE,on_click=close)]
        if dial not in page.overlay:
            page.overlay.append(dial)
        dial.open=True
        page.update()

    def get_rows(rows_data):
        return [
            ft.DataRow(
                cells=[
                    ft.DataCell(ft.Text(str(row[0]))),
                    ft.DataCell(ft.Text(str(row[1]))),
                    ft.DataCell(ft.Text(str(row[2]))),
                    ft.DataCell(ft.Text(str(row[3]))),
                    ft.DataCell(ft.Text(str(row[4]))),
                    ft.DataCell(ft.Text(str(row[5]))),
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
            fdt.DataColumn2(ft.Text('Ср. оценка'),on_sort=sort,fixed_width=150),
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
