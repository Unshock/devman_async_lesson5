import asyncio
from asyncio import Queue
from datetime import datetime
import aiofiles

import chat.constants as c
from chat.logging import logger, reader_logger
from chat.logic.connector import Connection
from chat.logic.history import save_messages
from chat.utils import get_formatted_dt


async def push_msg_from_server_to_queue(
    conn: Connection,
    messages_queue: Queue,
    history_queue: Queue,
    history_file=None,
):

    #history_handler = None
    try:
        # if history_file:
        #     history_handler = await aiofiles.open(history_file, mode='a')
        #     print(type(history_handler))

        await handle_connect_message(
            messages_queue
        )
        await handle_chat_msg(
            conn, messages_queue, history_queue, history_file
        )

    except asyncio.CancelledError:
        logger.warning('Reading chat has been interrupted')
        await save_messages(history_file, history_queue)
        raise

    except Exception as exc:
        logger.error(f'Exception registered during chat reading: {exc}')
        raise

    finally:
        await save_messages(history_file, history_queue)
        # if history_handler:
        #     await history_handler.close()
        await conn.close_connection()


async def handle_connect_message(
    messages_queue: Queue,
    #history_handler,
):

    formatted_dt = get_formatted_dt(datetime.now())
    formatted_message = c.MESSAGE_MASK.format(
        formatted_dt,
        'Установлено соединение',
    )

    reader_logger.debug(formatted_message)
    messages_queue.put_nowait(formatted_message)
    # if history_handler:
    #     await history_handler.write(formatted_message + '\n')


async def handle_chat_msg(
    conn: Connection,
    messages_queue: Queue,
    history_queue: Queue,
    history_file: str,
):

    while True:
        line_bytes = await conn.reader.readline()
        line = line_bytes.decode().strip()

        formatted_dt = get_formatted_dt(datetime.now())
        formatted_message = c.MESSAGE_MASK.format(formatted_dt, line)

        reader_logger.debug(line)
        messages_queue.put_nowait(formatted_message)
        await history_queue.put(formatted_message)

        if history_queue.full():
            await save_messages(history_file, history_queue)
