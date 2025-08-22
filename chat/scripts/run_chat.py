#!/usr/bin/env python
import asyncio

from chat import cli
#from chat.logging import logger
#from chat.logic.handle_message import send_message

from chat.logic.chat_gui import run_chat


def main():
    args = cli.parse_chat_args()
    # logger.debug(
    #     f'Start chat connection to chat with host: {args.host},'
    #     f' port: {args.port}, user_token: {args.user_token},'
    #     f' user_name: {args.user_name}'
    # )

    coroutine = run_chat(
        args.host,
        args.read_port,
        args.write_port,
        args.history,
    )
    asyncio.run(coroutine)


if __name__ == '__main__':
    main()
