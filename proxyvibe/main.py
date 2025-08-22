from nicegui import ui

APP_URL = 'http://localhost:8084'

@ui.page('/')
def main_page():
    ui.add_head_html('''
<style>
html, body {
  margin: 0 !important;
  padding: 0 !important;
}
.q-layout, .q-page-container, .q-page, .nicegui-content {
  padding: 0 !important;
  margin: 0 !important;
}
.glow {
  box-shadow: 0 0 8px #f59e0b, 0 0 12px #f59e0b;
}
</style>
''')

    with ui.column().classes('w-full h-screen no-wrap gap-0'):
        with ui.row().classes('w-full h-14 bg-yellow-400 items-center'):
            ui.button(on_click=lambda: ui.run_javascript("var iframe = document.getElementById('the-iframe'); iframe.src = iframe.src;"), icon='refresh').props('flat color=black').style('margin-left: 10px')
            ui.space()
            ui.button(icon='undo').props('flat color=black')
            ui.button(icon='vaping_rooms').props('unelevated color=amber-500 text-color=black').classes('glow').style('margin-right: 10px')

        with ui.element('div').classes('w-full flex-1'):
            ui.element('iframe').props(f"src={APP_URL} id=the-iframe").classes('w-full h-full').style('border: none; outline: none;')

ui.run()
