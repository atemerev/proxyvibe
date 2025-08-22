from nicegui import ui

APP_URL = 'https://localhost:8084'

with ui.header(elevated=True):
    ui.button(on_click=lambda: iframe.reload(), icon='refresh').props('flat color=white')
    ui.button('Vibe code', icon='vaping_rooms').props('flat color=white')
    ui.button(icon='undo').props('flat color=white')

iframe = ui.iframe(APP_URL).classes('w-full h-screen')

ui.run()
