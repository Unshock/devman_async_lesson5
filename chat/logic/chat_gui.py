import asyncio

from chat import gui
from chat.logic.connector import Connection
from chat.logic.read import push_msg_from_server_to_queue
from chat.logic.history import fill_queue_with_history_msg


async def run_chat(host, read_port, write_port, history=None):

    messages_queue = asyncio.Queue()
    fill_queue_with_history_msg(history, messages_queue)

    history_queue = asyncio.Queue(maxsize=10)
    sending_queue = asyncio.Queue()
    status_updates_queue = asyncio.Queue()

    read_connection = Connection(host, read_port)
    await read_connection.open_connection()

    write_connection = Connection(host, write_port)

    gui_draw_task = asyncio.create_task(
        gui.draw(messages_queue, sending_queue, status_updates_queue)
    )
    push_msg_from_server_task = asyncio.create_task(
        push_msg_from_server_to_queue(
            read_connection,
            messages_queue,
            history_queue,
            history
        )
    )

    tasks = [
        gui_draw_task,
        push_msg_from_server_task,
    ]

    await asyncio.gather(*tasks)
