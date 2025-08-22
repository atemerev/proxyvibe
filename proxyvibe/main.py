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
</style>
''')

    with ui.column().classes('w-full h-screen no-wrap gap-0'):
        with ui.row().classes('w-full bg-primary text-white items-center'):
            ui.button(icon='arrow_back').props('flat color=white')
            ui.button(on_click=lambda: ui.run_javascript("var iframe = document.getElementById('the-iframe'); iframe.src = iframe.src;"), icon='refresh').props('flat color=white')
            ui.space()
            ui.button(icon='vaping_rooms').props('flat color=white')

        with ui.element('div').classes('w-full flex-1'):
            ui.element('iframe').props(f"src={APP_URL} id=the-iframe").classes('w-full h-full').style('border: none; outline: none;')

ui.run()
