# chatapp/management/commands/train_bot.py
from django.core.management.base import BaseCommand
from chatapp.chatbot_service import trainer
import os

# Python 3.7+ preferred method
try:
    # importlib.resources.files is available in Python 3.9+. For 3.7/3.8 use importlib_resources package.
    from importlib import resources
except Exception:
    resources = None

import pkgutil


def find_chatterbot_corpus_english_path():
    """
    Try multiple ways to locate the installed chatterbot_corpus 'data/english' directory.
    Returns a filesystem path (string) or raises FileNotFoundError.
    """
    # 1) Preferred: importlib.resources.files (modern)
    if resources is not None:
        try:
            # this returns a Traversable object; convert to str path
            pkg = resources.files("chatterbot_corpus")
            english = pkg.joinpath("data").joinpath("english")
            if english.exists():
                return str(english)
        except Exception:
            # fallthrough to other methods
            pass

    # 2) pkgutil.get_loader -> module file location
    try:
        loader = pkgutil.get_loader("chatterbot_corpus")
        if loader is not None and hasattr(loader, "get_filename"):
            pkg_file = loader.get_filename()
        else:
            # fallback: import module and read __file__
            import importlib
            mod = importlib.import_module("chatterbot_corpus")
            pkg_file = getattr(mod, "__file__", None)

        if pkg_file:
            pkg_dir = os.path.dirname(pkg_file)
            candidate = os.path.join(pkg_dir, "data", "english")
            if os.path.isdir(candidate):
                return candidate
    except Exception:
        pass

    # 3) Last resort: check common site-packages locations (very defensive)
    import site
    for p in site.getsitepackages() + [site.getusersitepackages()]:
        candidate = os.path.join(p, "chatterbot_corpus", "data", "english")
        if os.path.isdir(candidate):
            return candidate

    raise FileNotFoundError("Could not locate chatterbot_corpus data/english on this system.")


class Command(BaseCommand):
    help = "Train the chatterbot using the English corpus"

    def handle(self, *args, **options):
        self.stdout.write("Training bot...")

        # Try the simple trainer API first (works when chatterbot_corpus is on import path)
        try:
            trainer.train("chatterbot.corpus.english")
            self.stdout.write(self.style.SUCCESS("Training complete (via module path)"))
            return
        except Exception:
            # Not fatal — try locating the corpus directory explicitly
            pass

        # Locate corpus path and train
        try:
            corpus_path = find_chatterbot_corpus_english_path()
            self.stdout.write(f"Found corpus at: {corpus_path}")
            trainer.train(corpus_path)
            self.stdout.write(self.style.SUCCESS("Training complete (via explicit path)"))
        except FileNotFoundError as e:
            self.stderr.write("ERROR: " + str(e))
            self.stderr.write(
                "Make sure the 'chatterbot-corpus' package is installed in the active virtualenv\n"
                "and that its 'data/english' folder exists. Try: pip install chatterbot-corpus"
            )
        except Exception as e:
            self.stderr.write("Unexpected error while training: " + str(e))
            raise
