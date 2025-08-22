import configargparse


def parse_chat_args():
    chat_parser = configargparse.ArgParser(
        default_config_files=['./config.yaml']
    )

    chat_parser.add_argument(
        '--host',
        '--CHAT_HOST',
        required=False,
        env_var='CHAT_HOST',
    )
    chat_parser.add_argument(
        '--read_port',
        '--CHAT_READ_PORT',
        required=False,
        env_var='CHAT_READ_PORT',
    )
    chat_parser.add_argument(
        '--write_port',
        '--CHAT_WRITE_PORT',
        required=False,
        env_var='CHAT_WRITE_PORT',
    )
    chat_parser.add_argument(
        '--history',
        '--CHAT_HISTORY_FILE',
        required=False,
        env_var='CHAT_HISTORY_FILE',
    )

    return chat_parser.parse_args()
