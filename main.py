import flet as ft
import flet_datatable2 as fdt


def main(page:ft.Page):
    page.title='College System'

    data=[[1,2,3,[1,2,3],5,6],[7,8,9,[4,5,6],11,12],[4,5,6,[7,8,9],8,9]]

    dial=ft.AlertDialog()

    def add_student(e):
        pass

    def search_student(e):
        def close(e):
            dial.open=False
            page.update()
        dial.title=ft.TextField(label='Введите имя или id')
        dial.content=ft.Container(
            content=[
                
            ]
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
            fdt.DataColumn2(ft.Text('Возвраст'),fixed_width=150),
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
                        ft.TextButton('Добавить студента',on_click=add_student),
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
