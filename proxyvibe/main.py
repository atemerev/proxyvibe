import asyncio
import os
import subprocess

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
.q-btn[disabled] {
  opacity: 0.4 !important;
}
</style>
''')

    git_state = {
        'history': [],
        'current_index': -1,
    }
    buttons = {}

    def run_git_command(command):
        try:
            result = subprocess.run(
                command,
                cwd=PROJECT_DIR,
                check=True,
                capture_output=True,
                text=True,
                encoding='utf-8'
            )
            return result.stdout.strip()
        except subprocess.CalledProcessError as e:
            ui.notify(f"Git command failed: {e.stderr}", type='negative')
            return None

    def update_button_states():
        can_undo = git_state['current_index'] > 0
        if can_undo:
            buttons['undo'].props(remove='disable')
        else:
            buttons['undo'].props(add='disable')

        can_redo = git_state['current_index'] < len(git_state['history']) - 1
        if can_redo:
            buttons['redo'].props(remove='disable')
        else:
            buttons['redo'].props(add='disable')

        commit_message = run_git_command(['git', 'log', '-1', '--pretty=%s'])
        if commit_message:
            if len(commit_message) > 128:
                commit_message = commit_message[:125] + '...'
            buttons['commit_message'].set_text(commit_message)
        else:
            buttons['commit_message'].set_text('')

    def reload_iframe():
        ui.run_javascript("var iframe = document.getElementById('the-iframe'); iframe.src = iframe.src;")

    def undo():
        if git_state['current_index'] > 0:
            git_state['current_index'] -= 1
            commit_hash = git_state['history'][git_state['current_index']]
            run_git_command(['git', 'reset', '--hard', commit_hash])
            update_button_states()
            reload_iframe()

    def redo():
        if git_state['current_index'] < len(git_state['history']) - 1:
            git_state['current_index'] += 1
            commit_hash = git_state['history'][git_state['current_index']]
            run_git_command(['git', 'reset', '--hard', commit_hash])
            update_button_states()
            reload_iframe()

    async def run_aider(prompt_message):
        output_area.clear()
        command = [
            'aider',
            '--model', 'openrouter/google/gemini-2.5-pro',
            '--no-auto-lint',
            '--no-attribute-author',
            '--no-attribute-committer',
            '--yes-always',
            '--no-pretty',
            '--message', prompt_message
        ]
        process = await asyncio.create_subprocess_exec(
            *command,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.STDOUT,
            cwd=PROJECT_DIR
        )
        while True:
            line = await process.stdout.readline()
            if not line:
                break
            output_area.push(line.decode('utf-8'))
        
        await process.wait()
        dialog.close()
        initialize_git_state()
        reload_iframe()

    with ui.dialog() as dialog, ui.card().classes('w-2/3 max-w-2xl'):
        ui.label('Vibe code').classes('text-h6')
        prompt_input = ui.textarea(label='Prompt for the coding agent').classes('w-full no-resize')
        output_area = ui.log().classes('w-full h-64 bg-stone-100 p-2 rounded text-xs font-mono')
        with ui.row().classes('w-full justify-end'):
            ui.button('Cancel', on_click=dialog.close).props('unelevated color=yellow-400 text-color=black')
            apply_button = ui.button('Apply', on_click=lambda: run_aider(prompt_input.value)).props('unelevated color=yellow-400 text-color=black')
            apply_button.bind_enabled_from(prompt_input, 'value', backward=bool)

    with ui.column().classes('w-full h-screen no-wrap gap-0'):
        with ui.row().classes('w-full h-14 bg-yellow-400 items-center shadow-md relative z-10'):
            ui.button(on_click=lambda: ui.run_javascript("var iframe = document.getElementById('the-iframe'); iframe.src = iframe.src;"), icon='refresh').props('flat color=black').style('margin-left: 10px')
            ui.space()
            buttons['commit_message'] = ui.label().classes('text-xs mr-2 self-center font-mono bg-black/10 rounded-md px-2 py-1')
            buttons['undo'] = ui.button(icon='undo', on_click=undo).props('flat color=black')
            buttons['redo'] = ui.button(icon='redo', on_click=redo).props('flat color=black disable')
            ui.button('Vibe code', icon='vaping_rooms', on_click=dialog.open).props('unelevated color=amber-500 text-color=black').classes('glow').style('margin-right: 10px')

        with ui.element('div').classes('w-full flex-1'):
            ui.element('iframe').props(f"src={APP_URL} id=the-iframe").classes('w-full h-full').style('border: none; outline: none;')

    def initialize_git_state():
        history_str = run_git_command(['git', 'log', '--pretty=%H'])
        if history_str:
            git_state['history'] = list(reversed(history_str.splitlines()))
            current_commit = run_git_command(['git', 'rev-parse', 'HEAD'])
            if current_commit in git_state['history']:
                git_state['current_index'] = git_state['history'].index(current_commit)
        update_button_states()

    initialize_git_state()

ui.run()
