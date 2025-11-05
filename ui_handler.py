import time
from data_handler import *
selected_device = demo.selected_device

symbol_list = {"Tick": "✔", "Wrong": "❌", "Empty": "⬜", "Full": "🟥", "Up": "↑", "Down": "↓", "Left": "←", "Right": "→","north_west": "↖",
    "south_east": "↘",
    "south_west": "↙",
    "north_east": "↗"}


def notify_symbol(symbol):
    asyncio.create_task(send_capture_command())
    demo.selected_symbol = symbol
    description = symbol_list.get(symbol, "Unknown")
    symbol_box_1.set_text(symbol)
    update_box1_label(description)
    asyncio.create_task(send_section_data(demo.section, symbol.lower(), 0))
    asyncio.create_task(updated_image_after_press())


def show(event: ValueChangeEventArguments):
    demo.section = event.value
    change_section(demo.section)

def set_device(device):
    global selected_device
    selected_device = device
    demo.selected_device = device
    dropdown_button.set_text(device)
    # device_label.set_text(f'Device: {selected_device}')
    device_box.set_text(selected_device)
    asyncio.create_task(updated_image_after_press())


def update_letter_label():
    asyncio.create_task(send_capture_command())
    letter_label.set_text(f'{demo.current_letter}')
    ui.update(letter_label)
    update_box2_label(demo.current_letter)
    symbol_box_2.set_text(demo.current_letter)

    asyncio.create_task(send_section_data(demo.section, demo.current_letter, 1))
    # ui.notify(f'"Sent -"{demo.current_letter}')
    asyncio.create_task(updated_image_after_press())


def update_number_label():
    asyncio.create_task(send_capture_command())
    number_label.set_text(f'{demo.number}')
    ui.update(number_label)
    update_box2_label(demo.number)
    symbol_box_2.set_text(demo.number)

    asyncio.create_task(send_section_data(demo.section, demo.number, 1))
    # ui.notify(f'"Sent -"{demo.number}')
    asyncio.create_task(updated_image_after_press())


def update_box1_label(symbol):
    box1_label.set_text(f'{symbol}')


def update_box2_label(character):
    box2_label.set_text(f'{character}')


def clear_box_label():
    box1_label.set_text('--')
    box2_label.set_text('--')

def change_section(new_section):
    global section
    section = new_section
    print(f"Active section changed to: {section}")
    asyncio.create_task(updated_image_after_press())



def increment_letter():
    demo.current_letter = chr(((ord(demo.current_letter) - 65 + 1) % 26) + 65)
    update_letter_label()


def decrement_letter():
    demo.current_letter = chr(((ord(demo.current_letter) - 65 - 1) % 26) + 65)
    update_letter_label()


def increment_number():
    demo.number += 1
    if demo.number > 9:
        demo.number = 9
    update_number_label()


def decrement_number():
    demo.number -= 1
    if demo.number <= 0:
        demo.number = 1
    update_number_label()


async def updated_image_after_press():
    asyncio.create_task(send_capture_command())
    for i in range(20):
        # img.force_reload()
        await update_image()  # Update the image
        await asyncio.sleep(0.5)


async def update_image():
    # download_image()
    asyncio.create_task(send_capture_command())
    img.force_reload()

async def reset_device():
    # asyncio.create_task(send_capture_command())
    section_map = ['A5', 'A6', 'A4', 'A3' ,'A1' ,'A2' , 'A7','A8' , 'A9', 'A10', 'A11', 'A12' ]
    for slot in section_map:
        asyncio.create_task(clear_data(slot))
        asyncio.create_task(send_capture_command())
        img.force_reload()
        await asyncio.sleep(2)  # Optional: Adjust the delay as necessary

async def initialize_display():
    asyncio.create_task(send_capture_command())
    asyncio.create_task(display_init())
    asyncio.create_task(send_capture_command())
    img.force_reload()

async def display_init():
    slot_all = ['A6','A5','A4','A3','A2','A1','A7','A8','A9','A10','A11','A12']
    slot_a = ['A5', 'A3', 'A1', 'A8', 'A10', 'A12']
    slot_char_a = ['A', 'B', 'C', 'D', 'E', 'F']
    slot_b = ['A6', 'A4', 'A2', 'A7', 'A9', 'A11']

    # await send_full_data(slot_all, img_data=img)
    await send_slot_data(slot_a, slot_char_a, img_data=img)
    await send_tick_data(slot_b, img_data=img)

with ui.header(elevated=True).style('background-color: #6a0dad').classes('items-center justify-between p-4'):
    ui.label('Smart Display').classes('text-3xl font-bold')
    ui.button(on_click=lambda: right_drawer.toggle(), icon='menu_open').props('flat color=white').style('font-size:19px')

with ui.row().classes('self-center'):
    device_label = ui.label(f'Device : ').classes('text-purple text-2xl font-bold').style('margin-top: 5px')
    device_box = ui.label('- -').classes('border p-4 text-xl text-center').style(
        'width: 150px; height: 40px; border: 2px solid purple; background: linear-gradient(145deg, #f5f7fa, #e0e4e8); color: purple; border-radius: 12px; display: flex; justify-content: center; align-items: center; font-size: 20px; padding: 10px;')

with ui.row().classes('self-center'):
    ui.label('Choose Section :').classes('text-purple text-2xl font-bold').style('margin-top: 5px')
    ui.label('L :').classes('text-purple text-2xl font-bold').style('margin-top: 5px; margin-left:10px')
    ui.radio(['A', 'B', 'C'], value='A', on_change=show).props('inline color=purple').style('margin-bottom: 0px;margin-left:2px')
    ui.label('R :').classes('text-purple text-2xl font-bold').style('margin-top: 5px; margin-left:10px')
    ui.radio(['D','E','F'], value='D', on_change=show).props('inline color=purple').style('margin-bottom: 0px')

with ui.row().classes('self-center'):
    with ui.column():
        with ui.card().classes('self-center').style('width:345px; height:270px'):

            with ui.row().classes('self-center'):
                ui.button(icon='done',color='#6a0dad').classes('text-white text-2xl').on_click(lambda: notify_symbol('Tick')).style('width: 50px; height: 50px; margin: 0 5px; border-radius:10px')
                ui.button(icon="clear",color='#6a0dad').classes('text-white text-2xl').on_click(lambda: notify_symbol('Wrong')).style('width: 50px; height: 50px; margin: 0 5px; border-radius:10px')
                ui.button(icon="check_box_outline_blank",color='#6a0dad').classes('text-white text-2xl').on_click(lambda: notify_symbol('Empty')).style('width: 50px; height: 50px; margin: 0 5px; border-radius:10px')
                ui.button('🟥',color='#6a0dad').classes('text-white text-2xl').on_click(lambda: notify_symbol('Full')).style('width: 50px; height: 50px; margin: 0 5px; border-radius:10px')

            with ui.row().classes('self-center').style('margin:12px;margin-top:2px'):
                ui.button(icon="arrow_upward",color='#6a0dad').classes('text-white text-2xl').on_click(lambda: notify_symbol('Up')).style('width: 50px; height: 50px; margin: 0 5px; border-radius:10px')
                ui.button(icon="arrow_downward",color='#6a0dad').classes('text-white text-2xl').on_click(lambda: notify_symbol('Down')).style('width: 50px; height: 50px; margin: 0 5px; border-radius:10px')
                ui.button(icon="west",color='#6a0dad').classes('text-white text-2xl').on_click(lambda: notify_symbol('Left')).style('width: 50px; height: 50px; margin: 0 5px ; border-radius:10px')
                ui.button(icon="east",color='#6a0dad').classes('text-white text-2xl').on_click(lambda: notify_symbol('Right')).style('width: 50px; height: 50px; margin: 0 5px; border-radius:10px')
                ui.button(icon="north_east", color='#6a0dad').classes('text-white text-2xl').on_click(lambda: notify_symbol('north_east')).style('width: 50px; height: 50px; margin: 0 5px; border-radius:10px')
                ui.button(icon="north_west", color='#6a0dad').classes('text-white text-2xl').on_click(lambda: notify_symbol('north_west')).style('width: 50px; height: 50px; margin: 0 5px; border-radius:10px')
                ui.button(icon="south_east", color='#6a0dad').classes('text-white text-2xl').on_click(lambda: notify_symbol('south_east')).style('width: 50px; height: 50px; margin: 0 5px; border-radius:10px')
                ui.button(icon="south_west", color='#6a0dad').classes('text-white text-2xl').on_click(lambda: notify_symbol('south_west')).style('width: 50px; height: 50px; margin: 0 5px; border-radius:10px')
        with ui.card().classes('self-center').style('width:345px; height:190px'):
            with ui.row().classes('self-center'):
                ui.button('+',color='#6a0dad').classes('text-white text-2xl').on_click(increment_letter).style('width: 50px; height: 50px; margin: 0 10px; font-size:28px').props('rounded')
                letter_label = ui.label(f'{demo.current_letter}').classes('text-black text-4xl').style('margin: 10px 10px; font-size:28px')
                ui.button('-',color='#6a0dad').classes('text-white text-2xl').on_click(decrement_letter).style('width: 50px; height: 50px; margin: 0 10px; font-size:28px').props('rounded')


            with ui.row().classes('self-center'):
                ui.button('+', color='#6a0dad').classes('text-white text-2xl').on_click(increment_number).style('width: 50px; height: 50px; margin: 0 10px; font-size:28px').props('rounded')
                number_label = ui.label(f'{demo.number}').classes('text-black text-4xl').style('margin: 10px 10px; font-size:28px')
                ui.button('-', color='#6a0dad').classes('text-white text-2xl').on_click(decrement_number).style('width: 50px; height: 50px; margin: 0 10px; font-size:28px').props('rounded')

    with ui.card().classes('self-center'):
        ui.label('Simulated Display').classes('text-purple text-2xl font-bold self-center')

        with ui.row().classes('self-center'):
            with ui.column().classes('self-center'):
                box1_label = ui.label('--').classes('border p-4 text-xl text-center').style('width: 150px; height: 160px; border: 2px solid #000000; background-color: black; color: red; border-radius: 12px; display: flex; justify-content: center; align-items: center; font-size: 104px; padding: 10px; margin-right: 5    px')
                symbol_box_1 = ui.label('').classes('border p-4 text-xl text-center').style('width: 150px; height: 30px; border: 2px solid #7c4dff; background: linear-gradient(145deg, #f5f7fa, #e0e4e8); color: #7c4dff; border-radius: 1px; display: flex; justify-content: center; align-items: center; font-size: 24px; padding: 10px;')
            with ui.column().classes('self-center'):
                box2_label = ui.label('--').classes('border p-4 text-xl text-center').style('width: 150px; height: 160px; border: 2px solid #000000; background-color: black; color: red; border-radius: 12px; display: flex; justify-content: center; align-items: center; font-size: 124px; padding: 10px;')
                symbol_box_2 = ui.label('').classes('border p-4 text-xl text-center').style('width: 150px; height: 30px; border: 2px solid #7c4dff; background: linear-gradient(145deg, #f5f7fa, #e0e4e8); color: #7c4dff; border-radius: 1px; display: flex; justify-content: center; align-items: center; font-size: 24px; padding: 10px;')

        ui.label('Real Time Image').classes('text-purple text-2xl font-bold self-center')

        with ui.row().classes('self-center').style('width: 350px; height: 200px'):
            # img = ui.image('/images/captured_image.jpeg')
            img = ui.image('https://smartdisplay-leapmile-com.blr1.digitaloceanspaces.com/captured_images/captured_image.jpeg')

        app.on_startup(send_capture_command)

        with ui.row().classes('self-center'):
            ui.button(icon='rotate_right', on_click=update_image, color='white').classes('self-center')

with ui.right_drawer(fixed=False).style('background-color: grey; opacity:0.8').props('bordered') as right_drawer:
    with ui.dialog() as dialog, ui.card():
        dropdown_button = ui.dropdown_button('--', auto_close=True, color='purple').style('width: 200px; height: 50px; margin: 0 0px')
        with dropdown_button:
            ui.item("PICK_1001", on_click=lambda: set_device("PICK_1001"))
            ui.item("PICK_1002", on_click=lambda: set_device("PICK_1002"))
            ui.item("PICK_1003", on_click=lambda: set_device("PICK_1003"))
            ui.item("PICK_1004", on_click=lambda: set_device("PICK_1004"))

        ui.button('Connect', color='#6a0dad', on_click=lambda: [ui.notify(f'Connected device: {selected_device}'), dialog.close(), right_drawer.toggle()]).classes(
            'text-white').props('rounded').style('margin: 0 55px')

    ui.button(icon='arrow_forward_ios', on_click=lambda: right_drawer.toggle(), color='white').classes('text-black text-1xl font-bold').props('rounded').style('width: 10px; height: 10px; margin: 0 0px')
    ui.button('Select Device', on_click=dialog.open, color='purple').style('width: 190px; height: 10px; margin: 0 0px')
    ui.button('Reset Device', on_click=reset_device, color='purple').style('width: 190px; height: 10px; margin: 0 0px')
    ui.button('Display Test', on_click=initialize_display, color='purple').style('width: 190px; height: 10px; margin: 0 0px')

    app.on_startup(updated_image_after_press())

with ui.footer().style('background-color: #6a0dad').classes('items-center justify-center p-1'):
    ui.label('LEAPMILE ROBOTICS').classes('text-white text-5l')
ui.run(title='Pick To Light')