from nicegui import ui

APP_URL = 'http://localhost:8084'

@ui.page('/')
def main_page():
    ui.query('body').style('margin: 0;')
    ui.query('.q-page').style('padding: 0;')

    context = {}

    with ui.column().classes('w-full h-screen no-wrap gap-0'):
        with ui.row().classes('w-full bg-primary text-white items-center'):
            ui.button(on_click=lambda: ui.run_javascript(f'getElement({context["iframe"].id}).$el.contentWindow.location.reload()'), icon='refresh').props('flat color=white')
            ui.button('Vibe code', icon='vaping_rooms').props('flat color=white')
            ui.button(icon='undo').props('flat color=white')

        context['iframe'] = ui.element('iframe').props(f'src={APP_URL}').classes('w-full flex-grow')

ui.run()
