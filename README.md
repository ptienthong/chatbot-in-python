# chatbot-in-python
a terminal client that allows you to chat with a bot using Django/Python and Chatterbot

## Dependencies
- [Django](https://www.djangoproject.com/)
- [Chatterbot](https://pypi.org/project/ChatterBot/)

## Installation
1. Clone the repo
```
git clone https://github.com/ptienthong/chatbot-in-python.git
```

2. Create a virtual environment
```
python -m venv venv
source venv/bin/activate
```

3. Install library
```
cd ~/chatbot-in-python
pip install --upgrade pip
pip install -r requirements.txt
```

## Run the code
If you have not activate your virtual environment, do
```
cd ~/chatbot-in-python
source venv/bin/activate
```

Train the bot (optional)
```
cd ~/chatbot-in-python/chatbot_project
python manage.py train_bot
```

Run ther server
```
cd ~/chatbot-in-python/chatbot_project
python manage.py runserver
```

Access chatbot by using in your browser
```
http://127.0.0.1:8000/chat/
```

## Example
```
> Good morning! How are you doing?
I am doing well, how about you?
> I am doing very well, thank you for asking.
happily you
> What are you up today?
A man in a mask.
```