import argparse
import datetime as dt
import os
from time import sleep

from dotenv import load_dotenv
import requests


def parse_args():
    parser = argparse.ArgumentParser(description="Monitor process and send tg message when it exits")

    parser.add_argument("pid", type=int)
    parser.add_argument("label", type=str)

    return parser.parse_args()


def load_config_from_env():
    load_dotenv()

    config = {
        "chat_id": os.environ["TELEGRAM_CHAT_ID"],
        "token": os.environ["TELEGRAM_BOT_TOKEN"],
    }

    return config


def send_telegram_message(msg_text, chat_id, telegram_bot_token):
   url_req = f"https://api.telegram.org/bot{telegram_bot_token}/sendMessage"
   query_params = dict(
        chat_id=chat_id,
        text=msg_text,
        parse_mode='html',
   )

   results = requests.get(url_req, params=query_params)


def send_process_exit_message(pid, label, chat_id, telegram_bot_token):
    message = f"Process {pid} \"{label}\" exited. Checked {dt.datetime.now().isoformat()}"
    send_telegram_message(message, chat_id, telegram_bot_token)


def is_pid_running(pid: int):
    try:
        os.kill(pid, 0)
        return True
    except OSError:
        print("Process exitted")
        return False
    except Exception as e:
        raise e


def main():
    args = parse_args()
    config = load_config_from_env()

    while True:
        if is_pid_running(args.pid):
            sleep(5)
            continue

        send_process_exit_message(args.pid, args.label, config["chat_id"], config["token"])
        break


if __name__ == "__main__":
    main()
