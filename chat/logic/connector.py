import asyncio

from chat.logging import logger


class Connection:
    def __init__(self, host, port):
        self._host = host
        self._port = port
        self._reader = None
        self._writer = None

    async def open_connection(self) -> None:
        logger.debug(
            f'Connecting to chat with host: {self._host}, port: {self._port}'
        )
        self._reader, self._writer = await asyncio.open_connection(
            self._host, self._port
        )

    async def close_connection(self) -> None:
        self._writer.close()
        await self._writer.wait_closed()

        logger.debug(
            f'Connecting to chat with host: {self._host},'
            f' port: {self._port} was closed'
        )

    @property
    def reader(self) -> asyncio.StreamReader:
        return self._reader

    @property
    def writer(self) -> asyncio.StreamWriter:
        return self._writer
