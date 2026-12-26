# CodeAlpha Basic Chatbot

## Project description

A simple rule-based chatbot written in Python. It responds to a small set of
predefined messages, handles unknown messages with a default reply, and ends
the conversation when the user types `bye` or `exit`. It can run in the
terminal or in a browser using a local Python server.

## Features

- Responds to `hello`, `hi`, `how are you`, `what is your name`, and
  `what can you do`.
- Matches messages without regard to uppercase/lowercase or extra surrounding
  spaces.
- Gives a helpful default response for unrecognized messages.
- Ends the chat on `bye` or `exit`.
- Includes a browser chat interface and a **New chat** option.

## Technologies used

- Python 3.10 or later
- Python standard library: `http.server`, `json`, and `mimetypes`
- HTML, CSS, and JavaScript for the browser interface

No external packages are required, so a `requirements.txt` file is not needed.

## Python installation requirements

Install Python 3.10 or later from [python.org](https://www.python.org/downloads/)
and make sure it is available in your terminal. In VS Code, install the Python
extension and select your Python interpreter.

## Download or clone

After creating a separate GitHub repository named `CodeAlpha_BasicChatbot`,
clone it with:

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/CodeAlpha_BasicChatbot.git
cd CodeAlpha_BasicChatbot
```

Replace `YOUR_GITHUB_USERNAME` with your GitHub username. Alternatively, use
GitHub's **Code > Download ZIP** option and extract the project folder.

## Run in the terminal

Open the project folder in the VS Code terminal and run:

```powershell
py -3 chatbot.py
```

Type a message at the `You:` prompt. Type `bye` or `exit` to end the
conversation.

## Run in a browser

Start the local Python server from the project folder:

```powershell
py -3 web_app.py
```

Keep the terminal open, then open <http://127.0.0.1:8002> in your browser.
Type a message and press **Send**. Type `bye` or `exit` to finish; select
**New chat** to begin again. Press **Ctrl+C** in the terminal to stop the
server. No external packages or internet connection are needed.

## Sample output

```text
Welcome to the CodeAlpha Basic Chatbot!
Hi! I'm a simple chatbot. Try saying hello, asking how I am, asking my name,
or asking what I can do. Type 'bye' or 'exit' to finish.
You: HELLO
Bot: Hi! Welcome to my chatbot.
You: what is your name
Bot: I'm a Python chatbot created for the CodeAlpha internship.
You: bye
Bot: Goodbye! Have a nice day.
```

## Concepts learned

- Strings and case-insensitive matching
- Functions and return values
- Dictionaries
- `while` loops and `if`/`elif`/`else` logic
- User input and output
- A small Python HTTP server for the optional browser interface

## Author

Santosh Lamani

## Internship

CodeAlpha Python Programming Internship
