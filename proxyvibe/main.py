from nicegui import ui

APP_URL = 'http://localhost:8084'

iframe = ui.element('iframe').props(f'src={APP_URL}').classes('w-full h-full')

with ui.header(elevated=True):
    ui.button(on_click=lambda: ui.run_javascript(f'getElement({iframe.id}).$el.contentWindow.location.reload()'), icon='refresh').props('flat color=white')
    ui.button('Vibe code', icon='vaping_rooms').props('flat color=white')
    ui.button(icon='undo').props('flat color=white')

ui.query('.q-page').style('padding: 0 !important; height: 100%;')
ui.run()
