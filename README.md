# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "System shall prompt user for task title",
      "System shall validate that title is non-empty",
      "System shall create new Todo object with provided title",
      "System shall add the new task to the todo list",
      "System shall confirm successful task creation",
      "System shall display all todo items in indexed list format",
      "System shall show completion status using visual indicators (\u2713 for done, space for pending)",
      "System shall display message when no items exist",
      "System shall show items in the format: \"index. [status] title\"",
      "System shall display current task list before allowing selection",
      "System shall prompt user for task index to toggle",
      "System shall validate the provided index",
      "System shall toggle the completion status of the selected task",
      "System shall provide feedback on successful toggle operation",
      "System shall handle invalid index inputs gracefully",
      "System shall display current task list before allowing selection",
      "System shall prompt user for task index to remove",
      "System shall validate the provided index",
      "System shall remove the selected task from the list",
      "System shall provide feedback on successful removal",
      "System shall handle invalid index inputs with appropriate error messages",
      "System shall display main menu with all available options",
      "System shall accept user choice input (1-5)",
      "System shall execute corresponding functionality based on user choice",
      "System shall handle invalid menu selections",
      "System shall provide exit option to terminate application",
      "System shall handle keyboard interrupts gracefully"
    ],
    "non_functional_requirements": [
      "Application startup time shall not exceed 2 seconds",
      "Response time for user actions shall not exceed 1 second",
      "System shall handle up to 1000 todo items efficiently",
      "System shall handle invalid user inputs without crashing",
      "System shall provide graceful error handling for all exceptions",
      "System shall maintain data integrity during runtime",
      "Menu options shall be clearly labeled and numbered",
      "Error messages shall be informative and user-friendly",
      "User shall be able to learn basic operations within 5 minutes",
      "Code shall follow object-oriented design principles",
      "Classes shall have clear separation of concerns",
      "Code shall include appropriate error handling",
      "Command-line interface with text-based menu system",
      "Clear prompts for user input",
      "Consistent formatting for task display",
      "Visual status indicators for task completion",
      "Error messages for invalid inputs"
    ],
    "constraints": [
      "Console-based interface only",
      "No persistent storage (data lost when application closes)",
      "Single-user application",
      "Python runtime environment required",
      "Standard Python libraries (no external dependencies)",
      "Terminal or console environment for execution"
    ],
    "uml_entities": [
      {
        "name": "Todo",
        "attributes": [
          "title: string",
          "completion_status: boolean"
        ],
        "methods": [
          "__init__(title: string)",
          "toggle_status()",
          "__str__()"
        ]
      },
      {
        "name": "TodoList",
        "attributes": [
          "items: list<Todo>"
        ],
        "methods": [
          "add_item(todo: Todo)",
          "remove_item(index: int)",
          "get_item(index: int)",
          "toggle_item_status(index: int)",
          "display_items()",
          "get_num_items()"
        ]
      },
      {
        "name": "TodoUI",
        "attributes": [
          "todo_list: TodoList"
        ],
        "methods": [
          "display_menu()",
          "get_user_choice()",
          "run()",
          "create_task()",
          "view_tasks()",
          "toggle_task_status()",
          "remove_task()",
          "display_message(message: string)",
          "get_input(prompt: string)"
        ]
      }
    ],
    "relationships": [
      {
        "from": "TodoList",
        "to": "Todo",
        "type": "composition",
        "label": "manages/contains"
      },
      {
        "from": "TodoUI",
        "to": "TodoList",
        "type": "association",
        "label": "interacts with"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "User",
          "type": "actor"
        },
        {
          "name": "TodoUI",
          "type": "boundary"
        },
        {
          "name": "TodoList",
          "type": "control"
        },
        {
          "name": "Todo",
          "type": "entity"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "User",
          "to": "TodoUI",
          "message": "select 'Toggle Task' option"
        },
        {
          "order": 2,
          "from": "TodoUI",
          "to": "TodoList",
          "message": "display_items()"
        },
        {
          "order": 3,
          "from": "TodoList",
          "to": "TodoUI",
          "message": "return formatted_task_list"
        },
        {
          "order": 4,
          "from": "TodoUI",
          "to": "User",
          "message": "display task_list and prompt for index"
        },
        {
          "order": 5,
          "from": "User",
          "to": "TodoUI",
          "message": "enter_task_index(index)"
        },
        {
          "order": 6,
          "from": "TodoUI",
          "to": "TodoList",
          "message": "toggle_item_status(index)"
        },
        {
          "order": 7,
          "from": "TodoList",
          "to": "Todo",
          "message": "toggle_status()"
        },
        {
          "order": 8,
          "from": "Todo",
          "to": "TodoList",
          "message": "return new_status"
        },
        {
          "order": 9,
          "from": "TodoList",
          "to": "TodoUI",
          "message": "return success/failure"
        },
        {
          "order": 10,
          "from": "TodoUI",
          "to": "User",
          "message": "display confirmation/error message"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "User",
          "alias": "A1"
        }
      ],
      "system_boundary": {
        "name": "Todo Application",
        "use_cases": [
          {
            "name": "Create Todo Item",
            "alias": "UC1"
          },
          {
            "name": "View Todo Items",
            "alias": "UC2"
          },
          {
            "name": "Toggle Todo Item Status",
            "alias": "UC3"
          },
          {
            "name": "Remove Todo Item",
            "alias": "UC4"
          },
          {
            "name": "Navigate Menu",
            "alias": "UC5"
          },
          {
            "name": "Exit Application",
            "alias": "UC6"
          }
        ]
      },
      "associations": [
        {
          "from": "A1",
          "to": "UC1"
        },
        {
          "from": "A1",
          "to": "UC2"
        },
        {
          "from": "A1",
          "to": "UC3"
        },
        {
          "from": "A1",
          "to": "UC4"
        },
        {
          "from": "A1",
          "to": "UC5"
        },
        {
          "from": "A1",
          "to": "UC6"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-6024febf/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-6024febf/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
