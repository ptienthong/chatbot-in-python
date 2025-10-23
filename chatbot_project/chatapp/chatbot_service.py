from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer
import os

# create one global bot instance reused by views
bot = ChatBot(
    'DjangoTerminalBot',
    storage_adapter='chatterbot.storage.SQLStorageAdapter',
    logic_adapters=[
        'chatterbot.logic.BestMatch',
        'chatterbot.logic.TimeLogicAdapter',
        'chatterbot.logic.MathematicalEvaluation'
    ],
    database_uri=os.environ.get('CHATTERBOT_DATABASE_URI', 'sqlite:///chatterbot.db'),
    
)

# optional: trainer (run training from a management command or at startup carefully)
trainer = ChatterBotCorpusTrainer(bot)
