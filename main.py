"""CLI entrypoint for ConduBot CR chatbot."""

from app import ConduBotCR


def run_cli() -> None:
    bot = ConduBotCR()
    print(bot.greeting())

    while True:
        user_input = input("Tú: ")
        if bot.should_exit(user_input):
            print(f"{bot.farewell()}")
            break
        print(f"ConduBot CR: {bot.reply(user_input)}")


if __name__ == "__main__":
    run_cli()
