# AI Test Generator

An AI-powered tool that automatically generates comprehensive pytest test cases for any Python function using Claude.

Feed it a function → get a full test suite in seconds.

## What it does

Analyzes your Python code and generates test cases across four categories:

| Category | What it tests |
|---|---|
| Happy path | Normal inputs and expected outputs |
| Edge cases | Boundary values, empty inputs, extremes |
| Error cases | Invalid inputs, exceptions, type errors |
| Security | Injection attempts, unexpected characters |

Outputs a ready-to-run pytest file you can drop straight into your codebase.

## Demo
```
python3 cli.py example validate_notification

╭─────────────────────────────────────────────────────╮
│ AI Test Generator                                   │
│ Generating tests for: validate_notification         │
╰─────────────────────────────────────────────────────╯

╭──────────────────────── Function Analyzed ──────────────────────────╮
│ validate_notification_payload                                       │
│ Validates a push notification payload before sending to users       │
╰─────────────────────────────────────────────────────────────────────╯

╭──────────────────────┬────────────┬───────────────────────────────────╮
│ Test Name            │ Category   │ Description                       │
├──────────────────────┼────────────┼───────────────────────────────────┤
│ valid_payload        │ happy_path │ Valid user_id, message, and type  │
│ empty_user_id        │ error_case │ Empty user_id should raise error  │
│ message_too_long     │ error_case │ Message over 500 chars raises err │
│ invalid_notif_type   │ error_case │ Unknown type raises ValueError    │
│ sql_injection_userid │ security   │ SQL injection in user_id field    │
╰──────────────────────┴────────────┴───────────────────────────────────╯

✓ Saved to test_validate_notification.py
```

## Setup
```bash
git clone https://github.com/kajolgulabani171995/ai-test-generator.git
cd ai-test-generator
python3 -m venv venv
source venv/bin/activate
pip install anthropic rich python-dotenv
```

Create a `.env` file:
```
ANTHROPIC_API_KEY=your-api-key-here
```

## Run on built-in examples
```bash
python3 cli.py example divide
python3 cli.py example format_username
python3 cli.py example find_duplicates
python3 cli.py example calculate_discount
python3 cli.py example validate_notification
```

## Run on your own code
```bash
python3 cli.py file my_function.py
```

Point it at any Python file and it will generate a full test suite for it.

## Project structure
```
ai-test-generator/
├── generator.py      # Claude integration + test generation logic
├── cli.py            # CLI runner with rich terminal UI
├── examples.py       # 5 built-in example functions
└── .env              # API key (not committed)
```

## Extending

Add your own example in `examples.py`:
```python
EXAMPLE_6 = """
def your_function(x):
    # your code here
"""

ALL_EXAMPLES["your_function"] = EXAMPLE_6
```

Then run `python3 cli.py example your_function`.

## Tech stack

- Python 3.12
- Anthropic API (claude-haiku-4-5)
- Rich (terminal UI)
- python-dotenv