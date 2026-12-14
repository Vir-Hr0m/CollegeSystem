import flet as ft
import flet_datatable2 as fdt



def main(page:ft.Page):
    page.title='College System'

    data=[[1,2,3,4,5,6],[4,5,6,7,8,9]]


    def add_student(e):
        pass

    def dellete_student(e):
        pass

    def search_student(e):
        pass

    page.add(
        ft.Column(
            expand=True,
            controls=[
                ft.Row(
                    controls=[
                        ft.TextButton('Добавить студента',on_click=add_student),
                        ft.TextButton('Удалить студента',on_click=dellete_student),
                        ft.TextButton('Поиск студента',on_click=search_student),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                ),
                ft.Divider(),
                fdt.DataTable2(
                    expand=True,
                    vertical_lines=ft.BorderSide(1,ft.Colors.GREY_900),
                    border=ft.Border.all(1,ft.Colors.GREY_800),
                    columns=[
                        fdt.DataColumn2(ft.Text('ID'),fixed_width=50),
                        fdt.DataColumn2(ft.Text('ФИО'),fixed_width=300),
                        fdt.DataColumn2(ft.Text('Возвраст'),fixed_width=150),
                        fdt.DataColumn2(ft.Text('Оценки')),
                        fdt.DataColumn2(ft.Text('Ср. оценка'),fixed_width=150),
                        fdt.DataColumn2(ft.Text('Рейтинг'),fixed_width=150)
                    ],
                    rows=[
                        ft.DataRow(cells=[ft.DataCell(ft.Text(c)) for c in row])
                        for row in data
                    ]
                )
            ]
        )
    )

if __name__ == "__main__":
    ft.run(main)
