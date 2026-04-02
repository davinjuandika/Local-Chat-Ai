# Ollama Chat 🤖

A simple AI chat app built with Python that runs locally on your PC using Ollama. No internet needed after setup!

## What is this?

Just a lightweight chat app that lets you talk to an AI (llama3.2) without opening a browser or terminal. Built with Python + Tkinter.

## Requirements

- Python 3.x
- Ollama installed on your PC
- llama3.2 model pulled

## Setup

**1. Install Ollama**

Go to [ollama.com](https://ollama.com) and download it for your OS.

**2. Pull the AI model**

```bash
ollama pull llama3.2
```

**3. Install Python dependencies**

```bash
pip install requests
```

**4. Run the app**

First start Ollama in the background:
```bash
ollama serve
```

Then in a new terminal:
```bash
python chat.py
```

## How to use

- Type your message in the input box at the bottom
- Press **Enter** or click **Send**
- Wait a few seconds for the AI to reply
- That's it!

## Notes

- Works completely offline after setup
- Uses llama3.2 by default, you can change the model in `chat.py` by editing the `MODEL` variable
- Tested on Windows 11

## Built with

- Python
- Tkinter
- Ollama
- llama3.2
