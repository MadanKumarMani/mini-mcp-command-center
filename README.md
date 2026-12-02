# Mini MCP-Based Command Centre

A lightweight task-management and analytics solution integrating **Telegram, IBM Context Forge, Trello, and Power BI** through the Model Context Protocol (MCP).

The project demonstrates how multiple MCP servers can be registered with a central gateway and accessed through a messaging-based command interface.

## 1. Project Overview

The Mini MCP-Based Command Centre provides a unified interface for managing Trello tasks and viewing task performance metrics through Telegram.

A Python-based Telegram bot processes user commands and routes application operations through the IBM Context Forge MCP Gateway. The gateway connects to two independent MCP servers:

- **Trello MCP Server:** Manages tasks and their statuses using the Trello REST API.
- **Power BI MCP Server:** Provides task analytics and KPI calculations using synchronized task data.

A Python synchronization script retrieves task information through the gateway and exports it to a CSV file. Power BI Desktop uses this CSV file as its reporting data source.

## 2. Architecture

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

    C --> P[Power BI Desktop]
    P --> D[Task Analytics Dashboard]
```

## 3. Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Messaging platform | Telegram Bot API |
| MCP Gateway | IBM Context Forge |
| Communication protocol | Model Context Protocol (MCP) |
| Gateway communication | JSON-RPC |
| Task management | Trello |
| External integration | Trello REST API |
| Data synchronization | Python, CSV |
| Analytics and visualization | Power BI Desktop |
| HTTP communication | Python Requests |
| Environment configuration | Python dotenv |

## 4. Key Features

### Telegram Command Interface

Users can interact with the system using Telegram commands:

| Command | Description |
|---|---|
| `/list` | Retrieve Trello tasks |
| `/create Task name` | Create a new Trello task |
| `/complete CARD_ID` | Mark a task as completed |
| `/summary` | Retrieve task performance KPIs |

### Trello MCP Server

The Trello MCP server exposes task-management tools through the Context Forge Gateway.

Implemented operations:

- Create tasks.
- List tasks.
- Assign tasks to members.
- Update task statuses.
- Prevent duplicate task creation through a name-based check.

The server communicates with Trello using its REST API.

### Power BI MCP Server

The Power BI MCP server exposes reporting tools for task analytics.

Available reporting operations:

- Task summary.
- Overdue task analysis.
- Completion rate calculation.

The reporting tools use the synchronized CSV dataset.

### Automated Data Synchronization

The Python synchronization script:

1. Requests task information through the Context Forge Gateway.
2. Retrieves the Trello task data.
3. Extracts task details.
4. Writes the information into `data/tasks.csv`.
5. Records a UTC synchronization timestamp.

The Telegram bot triggers this synchronization after successful task creation or status updates.

### Power BI Dashboard

The dashboard provides an overview of task performance.

Key metrics include:

- Total tasks.
- Pending tasks.
- In-progress tasks.
- Completed tasks.
- Overdue tasks.
- Completion rate.
- Task status distribution.

The Power BI Desktop report uses `data/tasks.csv` as its data source. After synchronization, the report can be updated using Power BI Desktop's Refresh functionality.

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
├── config/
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
├── README.md
├── TEST_CASES.md
├── MCP_Command_Centre_Dashboard.pbix
└── .gitignore
```

### Important Files

| File | Responsibility |
|---|---|
| `telegram_bot.py` | Main Telegram command processor and gateway client |
| `trello-mcp/server.py` | Implements Trello MCP tools |
| `powerbi-mcp/server.py` | Implements analytics MCP tools |
| `powerbi-mcp/sync_tasks.py` | Synchronizes Trello tasks into CSV through the gateway |
| `data/tasks.csv` | Shared reporting dataset |
| `MCP_Command_Centre_Dashboard.pbix` | Power BI dashboard |
| `requirements.txt` | Python dependencies |
| `TEST_CASES.md` | Project test cases |

## 6. How the System Works

1. A user sends a command through Telegram.
2. The Python Telegram bot interprets the command.
3. The bot sends a JSON-RPC tool request to IBM Context Forge.
4. Context Forge routes the request to the appropriate MCP server.
5. The Trello MCP server performs task operations using the Trello REST API, or the Power BI MCP server returns reporting results.
6. After successful task creation or status updates, the bot triggers the synchronization script.
7. The synchronization script retrieves task data through the gateway and updates the CSV file.
8. Power BI Desktop reads the synchronized CSV data and displays task analytics after refresh.

## 7. Setup and Configuration

### Prerequisites

- Python 3.12
- Git
- Telegram account and bot token
- Trello account and API credentials
- IBM Context Forge Gateway
- Power BI Desktop

### Install Python Dependencies

Clone the repository:

```bash
git clone https://github.com/MadanKumarMani/mini-mcp-command-center.git
cd mini-mcp-command-center
```

Create and activate a virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### Environment Variables

Create a `.env` file in the project root.

Configure the following variables:

```env
TELEGRAM_BOT_TOKEN=your_telegram_bot_token
TRELLO_API_KEY=your_trello_api_key
TRELLO_TOKEN=your_trello_token
MCPGATEWAY_BEARER_TOKEN=your_gateway_token
```

Use your own credentials. Never commit `.env` or expose API tokens publicly.


### Configure IBM Context Forge

IBM MCP Context Forge is used as the central gateway to register and route requests to the Trello and Power BI MCP servers.

**1. Install Context Forge**

Clone the official repository:

```bash
git clone https://github.com/IBM/mcp-context-forge.git
cd mcp-context-forge
```

Create and activate a virtual environment, then install the gateway dependencies according to the official installation instructions.

**2. Start the Gateway**

Start the Context Forge gateway using the configured Python environment:

```bash
mcpgateway --host 127.0.0.1 --port 4444
```

The gateway dashboard is available at:

`http://127.0.0.1:4444`

**3. Register MCP Servers**

Register the following MCP servers through the Context Forge dashboard:

| MCP Server | Endpoint |
|---|---|
| Trello MCP | `http://localhost:8000/mcp` |
| Power BI MCP | `http://localhost:8001/mcp` |

Configure the required gateway authentication and ensure both MCP servers are running and reachable.

**4. Verify Tool Registration**

After registration, verify that both servers are available and their tools are exposed through the gateway.

- Trello MCP: 4 tools for task management.
- Power BI MCP: 3 tools for reporting and KPI calculations.

The Telegram bot communicates with the gateway using JSON-RPC requests and the configured bearer token.

### Start the MCP Servers

Start the Trello MCP server in its own terminal:

```powershell
cd trello-mcp
.\.venv\Scripts\Activate.ps1
python server.py
```

Start the Power BI MCP server in another terminal:

```powershell
cd powerbi-mcp
.\.venv\Scripts\Activate.ps1
python server.py
```

Start the Context Forge Gateway in its configured environment.

Finally, start the Telegram bot from the project root:

```powershell
python telegram_bot.py
```

## 8. Testing

The system was tested through Telegram commands and gateway-routed MCP tool operations.

Test scenarios include:

- Creating a Trello task.
- Listing existing tasks.
- Updating a task status.
- Retrieving task summaries.
- Detecting duplicate task creation.
- Synchronizing task data into CSV.
- Verifying updated task information in Power BI Desktop.

Refer to [TEST_CASES.md](TEST_CASES.md) for the test scenarios.

## 9. Limitations and Future Improvements

### Current Limitations

- Power BI Desktop refresh is manual; CSV synchronization does not automatically refresh an already-open report.
- The reporting MCP tools calculate KPIs from the synchronized CSV dataset rather than querying a live Power BI Service semantic model.
- Power BI Service integration was not implemented because the project uses Power BI Desktop.
- The current implementation is designed as a local demonstration rather than a production deployment.

### Future Enhancements

- Integrate Power BI Service for automated dataset refresh.
- Add scheduled data synchronization.
- Implement more advanced task assignment and filtering.
- Add authentication and role-based access controls.
- Improve logging, monitoring, and error handling.
- Add more MCP servers and external integrations.

## 10. Project Objective

This project demonstrates practical implementation of MCP-based system integration, centralized tool routing, messaging-based automation, external API communication, data synchronization, and business analytics.

It illustrates how independent applications can work together through a centralized MCP gateway to provide a unified command and reporting experience.

---

**Developed as a Mini MCP-Based Command Centre**
