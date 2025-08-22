from nicegui import ui

APP_URL = 'http://localhost:8084'
PROJECT_DIR = '/home/aryeh/devel/vdemo2'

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
.no-resize textarea {
  resize: none !important;
}
button[disabled] {
  opacity: 0.5 !important;
}
</style>
''')

    with ui.dialog() as dialog, ui.card().classes('w-2/3 max-w-2xl'):
        ui.label('Vibe code').classes('text-h6')
        ui.textarea(label='Prompt for the coding agent').classes('w-full no-resize')
        output_area = ui.log().classes('w-full h-64 bg-stone-100 p-2 rounded')
        with ui.row().classes('w-full justify-end'):
            ui.button('Cancel', on_click=dialog.close).props('unelevated color=yellow-400 text-color=black')
            ui.button('Apply').props('unelevated color=yellow-400 text-color=black')

    with ui.column().classes('w-full h-screen no-wrap gap-0'):
        with ui.row().classes('w-full h-14 bg-yellow-400 items-center shadow-md relative z-10'):
            ui.button(on_click=lambda: ui.run_javascript("var iframe = document.getElementById('the-iframe'); iframe.src = iframe.src;"), icon='refresh').props('flat color=black').style('margin-left: 10px')
            ui.space()
            ui.button(icon='undo').props('flat color=black')
            ui.button(icon='redo').props('flat color=black disable')
            ui.button('Vibe code', icon='vaping_rooms', on_click=dialog.open).props('unelevated color=amber-500 text-color=black').classes('glow').style('margin-right: 10px')

        with ui.element('div').classes('w-full flex-1'):
            ui.element('iframe').props(f"src={APP_URL} id=the-iframe").classes('w-full h-full').style('border: none; outline: none;')

ui.run()
