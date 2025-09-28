# bot/management/commands/chatbot.py
import os
import sys
import time
from django.core.management.base import BaseCommand, CommandError

# ChatterBot imports
from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer

class Command(BaseCommand):
    help = "Open a terminal chat with a ChatterBot. Use --train to (re)train on the English corpus."

    def add_arguments(self, parser):
        parser.add_argument(
            "--train",
            action="store_true",
            help="Train the bot on the chatterbot-corpus (English).",
        )
        parser.add_argument(
            "--name",
            type=str,
            default="TerminalBot",
            help="Name of the bot instance (default: TerminalBot).",
        )

    def handle(self, *args, **options):
        bot_name = options["name"]

        # SQLite DB will be created in the Django project root
        project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        db_path = os.path.join(project_root, "..", "chatbot.sqlite3")
        db_uri = f"sqlite:///{os.path.normpath(db_path)}"

        # Initialize the ChatBot
        chatbot = ChatBot(
            bot_name,
            storage_adapter="chatterbot.storage.SQLStorageAdapter",
            database_uri=db_uri,
            logic_adapters=[
                {
                    "import_path": "chatterbot.logic.BestMatch",
                    "default_response": "I'm not sure I understood that.",
                    "maximum_similarity_threshold": 0.75,
                }
            ],
            read_only=False,  # set True if you don't want it to learn during conversation
        )

        if options["train"]:
            self.stdout.write(self.style.WARNING("Training on chatterbot-corpus (English)..."))
            trainer = ChatterBotCorpusTrainer(chatbot)
            trainer.train("chatterbot.corpus.english")
            self.stdout.write(self.style.SUCCESS("Training complete."))

        self.stdout.write(self.style.SUCCESS(f"\n{bot_name} is ready. Type 'exit' or 'quit' to leave.\n"))
        try:
            while True:
                user_input = input("user: ").strip()
                if user_input.lower() in {"quit", "exit"}:
                    self.stdout.write("bot: Bye! 👋")
                    break

                if not user_input:
                    continue

                # Get response
                try:
                    response = chatbot.get_response(user_input)
                    print(f"bot: {response}")
                except Exception as e:
                    # Fail gracefully so a weird input doesn’t crash the loop
                    print("bot: (Oops, I ran into an error generating a reply.)")
                    print(f"[debug] {e}", file=sys.stderr)

        except (KeyboardInterrupt, EOFError):
            self.stdout.write("\nbot: Bye! 👋")
