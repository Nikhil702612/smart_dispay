import time

from nicegui import ui,app
from nicegui.events import ValueChangeEventArguments
# from s3_helper import *

import json
from pathlib import Path
import aiohttp
import asyncio

# media = Path('../media')
# media.mkdir(exist_ok=True)
#
# s3_helper = S3Helper(
#         # endpoint_url='https://smartdisplay-leapmile-com.blr1.digitaloceanspaces.com',
#         endpoint_url='https://blr1.digitaloceanspaces.com',
#         region_name='blr1',
#         access_key='DO00YAL6QJKDEFJEWF34',
#         secret_key='pHk1+pPQDQ99K57CcPL+WSijhoLgE/w0kgCzg8cI+Po',
#         bucket_name='smartdisplay-leapmile-com'
#     )

class Demo:
    def __init__(self):
        self.number = 1
        self.current_letter = 'A'
        self.selected_symbol = None
        self.section = 'A'
        self.selected_device = 'PICK_1000'

demo = Demo()

base_url = 'https://appscrontest.qikpod.com:5500/publish/?topic='
headers = {
    'accept': 'application/json',
    'Content-Type': 'application/json'
}

async def send_data(slot_id, character):
    selected_device = demo.selected_device
    topic = f"{selected_device}"
    url = base_url + topic
    data = json.dumps({
        "slot": slot_id,
        "character": character
    })
    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(url, headers=headers, data=data) as response:
                response_data = await response.json()
                print("response_sent:",response_data)
                # time.sleep(0.5)
                return response_data
    except aiohttp.ClientError as e:
        print(f"Error: {e}")
        return None

async def send_capture_command():
    print("capture command sent!!")
    topic = "CAPTURE_1001"
    url = base_url + topic
    data = json.dumps({
        "Event": "capture"
    })
    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(url, headers=headers, data=data) as response:
                response_data = await response.json()
                return response_data
    except aiohttp.ClientError as e:
        print(f"Error: {e}")
        return None

async def send_stop_command():
    print("capture command sent!!")
    topic = "CAPTURE_1001"
    url = base_url + topic
    data = json.dumps({
        "Event": "stop"
    })
    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(url, headers=headers, data=data) as response:
                response_data = await response.json()
                return response_data
    except aiohttp.ClientError as e:
        print(f"Error: {e}")
        return None


# def download_image():
#     file_name = media/'captured_image.jpeg'
#     object_name = 'captured_images/captured_image.jpeg'
#     download_success = s3_helper.download_from_s3(file_name=str(file_name), object_name=object_name)
#     app.add_media_files('/images', media)

async def clear_data(slot_id):
    return await send_data(slot_id, 'empty')

async def send_section_data(section, value, index_value):
    section_map = {'A': ['A6', 'A5'], 'B': ['A4', 'A3'], 'C': ['A2', 'A1'],'D': ['A7', 'A8'],'E': ['A9', 'A10'],'F': ['A11', 'A12']}
    await send_data(section_map[section][index_value], value)

# async def display_init(slot_id):
#     return await send_data(slot_id, 'empty')



async def send_slot_data(slot_list, char_list, img_data):
    """
    Sends data for the provided list of slots and corresponding characters.
    """
    for idx, slot in enumerate(slot_list):
        asyncio.create_task(send_capture_command())
        img_data.force_reload()
        await send_data(slot, char_list[idx])
        print(f"Sent {char_list[idx]} to {slot}")
        await asyncio.sleep(2)  # Optional: Adjust the delay as necessary

async def send_tick_data(slot_list, img_data):

    for slot in slot_list:
        asyncio.create_task(send_capture_command())
        await send_data(slot, "tick")
        print(f"Sent tick to {slot}")
        img_data.force_reload()
        await asyncio.sleep(2)  # Optional: Adjust the delay as necessary

async def send_full_data(slot_list, img_data):

    for slot in slot_list:
        asyncio.create_task(send_capture_command())
        await send_data(slot, "full")
        print(f"Sent full to {slot}")
        img_data.force_reload()
        await asyncio.sleep(2)  # Optional: Adjust the delay as necessary
