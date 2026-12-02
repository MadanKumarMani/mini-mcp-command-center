# Mini MCP-Based Command Centre

A centralized task management and reporting system built using **Telegram Bot API, Python, IBM MCP Context Forge, Trello MCP, and Power BI MCP**.

The project allows users to manage tasks through Telegram commands, route operations through an MCP gateway, synchronize task data into a CSV file, and generate task-performance reports.

## 1. Project Overview

The Mini MCP-Based Command Centre demonstrates how multiple MCP servers can be integrated through IBM MCP Context Forge to build a centralized task management and reporting system.

Users interact with the application through a Telegram bot. A Python command processor interprets user commands and communicates with the IBM MCP Context Forge gateway using JSON-RPC.

The gateway routes requests to the appropriate MCP server:

- **Trello MCP Server:** Handles task creation, listing, assignment, and status updates through the Trello REST API.
- **Power BI MCP Server:** Reads synchronized task data from a CSV file and provides reporting metrics.
- **Python Data Synchronization Script:** Fetches task information through the MCP gateway and updates the CSV dataset.
- **Power BI Desktop:** Uses the CSV dataset to display task-performance metrics and visualizations.

The project demonstrates MCP-based integration, API communication, task automation, data synchronization, and reporting.

## 2. System Architecture

```mermaid
flowchart TD
    U[User] <--> T[Telegram]
    T <--> B[Python Telegram Bot]
    B <--> G[IBM Context Forge MCP Gateway]

    G <--> TM[Trello MCP Server]
    G <--> PM[Power BI MCP Server]

    TM <--> TR[Trello REST API]
    TR <--> TB[Trello Board]

    B -->|After successful task changes| S[Python Data Sync Script]
    S -->|List tasks through gateway| G
    S --> C[tasks.csv]

    C --> PM
    C --> P[Power BI Desktop]
    P --> D[Task Analytics Dashboard]
```

### Architecture Components

| Component | Responsibility |
|---|---|
| Telegram Bot | Provides the user interface for task management and reporting commands. |
| Python Command Processor | Parses commands and sends requests to the MCP gateway. |
| IBM MCP Context Forge | Acts as the central MCP gateway and routes tool requests to registered MCP servers. |
| Trello MCP Server | Executes task-management operations using the Trello REST API. |
| Power BI MCP Server | Reads task data from CSV and calculates reporting metrics. |
| Data Sync Script | Retrieves tasks through the gateway and updates the CSV dataset. |
| Power BI Desktop | Displays task analytics through an interactive dashboard. |

## 3. Technology Stack

- **Programming Language:** Python
- **Messaging Platform:** Telegram Bot API
- **MCP Gateway:** IBM MCP Context Forge
- **Integration Protocol:** Model Context Protocol (MCP)
- **Communication:** JSON-RPC, HTTP
- **Task Management:** Trello
- **External API:** Trello REST API
- **Data Storage / Synchronization:** CSV
- **Reporting and Visualization:** Power BI Desktop
- **Python Libraries:** Requests, python-dotenv, and other dependencies listed in `requirements.txt`

## 4. Key Features

### Telegram-Based Task Management

Users can interact with the system using Telegram commands.

| Command | Description |
|---|---|
| `/list` | Displays the existing tasks. |
| `/create Task name` | Creates a new task in Trello. |
| `/complete CARD_ID` | Updates a task's status to completed. |
| `/summary` | Generates a task-performance summary. |

### Trello Integration

The Trello MCP server provides task-management functionality through four tools:

- Create task
- List tasks
- Assign task
- Update task status

The server uses the Trello REST API to perform actual operations on the Trello board.

### Power BI MCP Integration

The Power BI MCP server provides reporting functionality through three tools:

- `get_task_summary`
- `get_overdue_tasks`
- `get_completion_rate`

These tools read the synchronized CSV dataset and calculate task-performance metrics.

### Automated Data Synchronization

The Python synchronization script retrieves task information through the MCP gateway and updates `data/tasks.csv`.

The Telegram bot triggers synchronization after successful task creation and completion/status updates.

### Power BI Dashboard

The Power BI Desktop dashboard presents task-performance information through KPI cards and visualizations, including:

- Total tasks
- Pending tasks
- In-progress tasks
- Completed tasks
- Overdue tasks
- Completion rate

## 5. Project Structure

```text
mini-mcp-command-center/
│
├── app/
│   ├── __init__.py
│   ├── command_parser.py
│   ├── main.py
│   └── telegram_bot.py
│
├── data/
│   └── tasks.csv
│
├── trello-mcp/
│   └── server.py
│
├── powerbi-mcp/
│   ├── server.py
│   └── sync_tasks.py
│
├── telegram_bot.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── architecture.md
├── TEST_CASES.md
└── MCP_Command_Centre_Dashboard.pbix
```

**Note:** The IBM MCP Context Forge source repository is maintained separately and is not included in this project repository.

## 6. How the System Works

### 6.1 Task Management Flow

1. The user sends a command through Telegram.
2. The Python Telegram bot receives and interprets the command.
3. The command processor sends a JSON-RPC request to the IBM MCP Context Forge gateway.
4. The gateway routes the request to the appropriate Trello MCP tool.
5. The Trello MCP server communicates with the Trello REST API.
6. Trello performs the requested task operation.
7. The result is returned through the MCP gateway to the Telegram bot.
8. The bot sends the response to the user.

### 6.2 Data Synchronization Flow

1. After a successful task creation or completion/status update, the Telegram bot triggers the Python synchronization script.
2. The script requests the latest task information through the MCP gateway.
3. The gateway routes the request to the Trello MCP server.
4. The retrieved task data is processed and written to `data/tasks.csv`.
5. The CSV dataset becomes the data source for the Power BI MCP reporting tools and Power BI Desktop dashboard.

### 6.3 Reporting Flow

1. The user sends `/summary` through Telegram.
2. The Python bot sends a reporting request through the MCP gateway.
3. The gateway routes the request to the Power BI MCP server.
4. The Power BI MCP server reads the synchronized CSV dataset.
5. It calculates the requested task-performance metrics.
6. The results are returned to the Telegram bot.

Power BI Desktop separately uses the same CSV dataset to display the dashboard. The Desktop report must be refreshed manually after the CSV file is updated.

## 7. Setup and Configuration

### 7.1 Prerequisites

Install or prepare the following:

- Python 3.12
- Git
- Telegram account and bot token
- Trello account and API credentials
- IBM MCP Context Forge
- Power BI Desktop

### 7.2 Clone the Project Repository

Open PowerShell and execute:

```powershell
git clone https://github.com/MadanKumarMani/mini-mcp-command-center.git

cd mini-mcp-command-center
```

### 7.3 Set Up the Main Python Environment

Create and activate a virtual environment:

```powershell
python -m venv .venv

.\.venv\Scripts\Activate.ps1
```

Install the project dependencies:

```powershell
pip install -r requirements.txt
```

### 7.4 Configure Environment Variables

Create a `.env` file in the project root directory.

Add the following variables:

```env
TELEGRAM_BOT_TOKEN=your_telegram_bot_token

TRELLO_API_KEY=your_trello_api_key
TRELLO_TOKEN=your_trello_token

MCPGATEWAY_BEARER_TOKEN=your_gateway_bearer_token
```

Replace the placeholder values with your actual credentials.

**Important:** Never upload your `.env` file or expose API tokens and credentials in the GitHub repository.

### 7.5 Set Up IBM MCP Context Forge

Clone the IBM MCP Context Forge repository separately:

```powershell
git clone https://github.com/IBM/mcp-context-forge.git

cd mcp-context-forge
```

Create and activate its virtual environment:

```powershell
python -m venv .venv

.\.venv\Scripts\Activate.ps1
```

Install the dependencies according to the IBM MCP Context Forge installation instructions for the version being used.

Start the gateway:

```powershell
mcpgateway --host 127.0.0.1 --port 4444
```

The gateway runs locally at:

```text
http://127.0.0.1:4444
```

Open the Context Forge dashboard and register the two MCP servers:

| MCP Server | Endpoint |
|---|---|
| Trello MCP | `http://localhost:8000/mcp` |
| Power BI MCP | `http://localhost:8001/mcp` |

After registration, verify that both servers are available and their tools are visible through the gateway.

Expected registered tools:

- Trello MCP: 4 tools
- Power BI MCP: 3 tools

### 7.6 Start the Trello MCP Server

Open a new PowerShell terminal:

```powershell
cd mini-mcp-command-center\trello-mcp
```

Activate its virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Start the server:

```powershell
python server.py
```

The Trello MCP server runs on port `8000`.

### 7.7 Start the Power BI MCP Server

Open another PowerShell terminal:

```powershell
cd mini-mcp-command-center\powerbi-mcp
```

Activate its virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Start the server:

```powershell
python server.py
```

The Power BI MCP server runs on port `8001`.

### 7.8 Start the Telegram Bot

Open another PowerShell terminal and navigate to the project root:

```powershell
cd mini-mcp-command-center
```

Activate the root virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Run the Telegram bot:

```powershell
python telegram_bot.py
```

Ensure that the Context Forge gateway and both MCP servers are running before starting the bot.

## 8. Testing

The project can be tested using Telegram commands.

| Test | Command | Expected Result |
|---|---|---|
| List tasks | `/list` | Displays tasks retrieved from Trello. |
| Create task | `/create Prepare project documentation` | Creates a task in Trello. |
| Complete task | `/complete CARD_ID` | Updates the selected task's status. |
| Generate summary | `/summary` | Returns task-performance metrics. |

Additional test cases and their expected results are documented in [TEST_CASES.md](TEST_CASES.md).

## 9. Limitations and Future Improvements

### Current Limitations

- The application is implemented as a local proof of concept.
- The Telegram command processor uses deterministic command parsing; an LLM is not required for the current implementation.
- The Power BI MCP server calculates metrics from the synchronized CSV file rather than querying a Power BI Service dataset.
- Power BI Desktop requires a manual refresh after the CSV is updated.
- Automatic synchronization is triggered by supported Telegram task changes. Changes made directly in Trello are not automatically synchronized by the bot.
- Duplicate task prevention uses task-name comparison. It is not an atomic operation, so simultaneous requests may still create duplicates.
- The system depends on the availability of the Telegram API, Trello API, MCP gateway, and registered MCP servers.

### Future Improvements

- Implement scheduled background data synchronization.
- Integrate Power BI Service for automated dataset refresh.
- Add more advanced task filters and reporting metrics.
- Introduce improved duplicate detection and concurrency handling.
- Add authentication and role-based access control.
- Deploy the application to a cloud environment.
- Integrate an LLM-based natural-language command interface if required.

## 10. Project Objective

The objective of this project is to demonstrate practical MCP-based system integration by connecting multiple services through IBM MCP Context Forge.

It brings together messaging, task management, API communication, data synchronization, and reporting in a single workflow.

Through this implementation, the project demonstrates how MCP servers can expose tools to a centralized gateway, allowing different applications and services to communicate through a common integration layer.

---

**Built with Python, Telegram Bot API, IBM MCP Context Forge, Trello MCP, and Power BI.**
