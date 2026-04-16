import flet as ft

def main(page: ft.Page):

    def cambiar(e):
        pepperoni.visible = switchPep.value
        maiz.visible = switchmaiz.value
        jamon.visible = switchjamon.value
        page.update()

    base = ft.Image(src="assets/pizzabase.jpg", width=400, height=400)
    pepperoni = ft.Image(src="assets/peperoni.png", visible=False)
    maiz = ft.Image(src="assets/maiz.png", visible=False)
    jamon = ft.Image(src="assets/jamon.png", visible=False)

    switchPep = ft.Switch(label="peperoni", on_change=cambiar)
    switchjamon = ft.Switch(label="jamon", on_change=cambiar)
    switchmaiz = ft.Switch(label="maiz", on_change=cambiar)

    page.add( 
        ft.Row([
            ft.Stack([base, pepperoni, maiz, jamon]),
            ft.Column([switchjamon, switchPep, switchmaiz])
        ])
    )

ft.run(main)