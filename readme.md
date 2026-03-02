# Customer Support Project

## Overview
This project provides a simple customer support solution using LangChain and language models.

## Features
- It can be used as a RAG system to answer your questions based on the documents related to the company. **You can Add documents of the company to data/rag/**
- It can work on the responding the refund request based on the JSONL files on **data/db/ path**.


## Installation
```bash
pip install -r requirements.txt
```


## Usage

**Running the Project:**
- Without UI: `python main.py`
- With UI: `chainlit run app.py`

## Project Structure
```
.
├── README.md
├── agents.py
├── app.py
├── chainlit.md
├── config.py
├── db.py
├── handlers.py
├── main.py
├── prompts.py
├── requirements.txt
├── response_format.py
├── retriever.py
├── router.py
├── setup_env.py
├── subagents.py
├── tool_helpers.py
├── utils.py
└── data
    ├── db
    │   ├── customer.jsonl
    │   ├── orders.jsonl
    │   └── refunds.jsonl
    └── rag
```

## Configuration
Add your langsmith API key to the setup_env.py file, if you would like to trace the prompts, or you can comment the setup_langsmith() function on the file you are using.

## Contributing
Submit issues and pull requests to improve the project.

## License
MIT License
