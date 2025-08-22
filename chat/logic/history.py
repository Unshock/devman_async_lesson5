from asyncio import Queue, QueueEmpty

import aiofiles


async def save_messages(filepath: str, queue: Queue):

    if not filepath:
        return

    async with aiofiles.open(filepath, 'a') as file:
        while True:
            try:
                msg = queue.get_nowait()
            except QueueEmpty:
                break

            await file.write(msg + '\n')
            queue.task_done()

        return


def fill_queue_with_history_msg(filepath: str, queue: Queue, limit=500):
    with open(filepath, 'r') as file:
        lines = file.readlines()
        limit = min(len(lines), limit)
        for i in range(limit):
            queue.put_nowait(lines[-i].strip())
