from django.core.management.base import BaseCommand
from chatapp.chatbot_service import trainer
from chatterbot_corpus import corpus

class Command(BaseCommand):
    help = 'Train the chatterbot using the English corpus'

    def handle(self, *args, **options):
        self.stdout.write('Training bot...')
        # Use the correct absolute path to the corpus data
        corpus_path = corpus.get_file_path('chatterbot.corpus.english')
        trainer.train(corpus_path)
        self.stdout.write(self.style.SUCCESS('Training complete'))
