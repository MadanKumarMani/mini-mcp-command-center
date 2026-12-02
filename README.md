# Mini MCP-Based Command Centre

## 1. Project Overview

The Mini MCP-Based Command Centre is a messaging-driven task management and reporting application built using Python, Telegram, IBM MCP Context Forge, Trello MCP, and Power BI MCP.

It allows users to manage tasks through Telegram commands while routing application operations through a centralized MCP gateway.

Task information is synchronized from Trello into a CSV file, which is used by Power BI MCP for KPI calculations and Power BI Desktop for dashboard visualization.

## 2. Architecture

The application follows a centralized MCP gateway architecture.

- Telegram acts as the messaging interface.
- Python processes user commands.
- IBM MCP Context Forge routes tool requests.
- Trello MCP manages task operations.
- Power BI MCP provides task reporting and KPI calculations.
- A Python synchronization script exports Trello data to CSV.
- Power BI Desktop visualizes task performance.

See `architecture.md` for the architecture diagram.

## 3. Technology Stack

| Component | Technology |
|---|---|
| Messaging | Telegram Bot API |
| Command processor | Python |
| MCP Gateway | IBM MCP Context Forge |
| Task management | Trello MCP |
| Reporting | Power BI MCP |
| Data synchronization | Python, CSV |
| Dashboard | Power BI Desktop |
| Communication | JSON-RPC, HTTP |

## 4. Features

### Telegram Commands

| Command | Description |
|---|---|
| `/list` | List all Trello tasks |
| `/create Task name` | Create a new task |
| `/complete CARD_ID` | Mark a task as completed |
| `/summary` | Display task performance KPIs |

### Trello MCP
- Create tasks.
- List tasks.
- Update task status.
- Prevent duplicate task creation.

### Power BI MCP
- Calculate total tasks.
- Calculate pending and completed tasks.
- Calculate overdue tasks.
- Calculate task completion rate.

### Data Synchronization
- Retrieve Trello tasks through Context Forge.
- Export task information into `data/tasks.csv`.
- Automatically trigger CSV synchronization after successful task creation and completion.

## 5. Project Structure

```text
mini-mcp-command-center/
│
├── telegram_bot.py
├── .env
├── requirements.txt
├── architecture.md
├── MCP_Command_Centre_Dashboard.pbix
│
├── mcp-context-forge/
│
├── trello-mcp/
│   └── server.py
│
├── powerbi-mcp/
│   ├── server.py
│   └── sync_tasks.py
│
└── data/
    └── tasks.csv
```

## 6. Configuration

Create a `.env` file in the project root.

Configure the following environment variables:

```env
TELEGRAM_BOT_TOKEN=your_telegram_bot_token
MCPGATEWAY_BEARER_TOKEN=your_gateway_token
TRELLO_API_KEY=your_trello_api_key
TRELLO_TOKEN=your_trello_token
```

Never commit your `.env` file or expose API credentials in GitHub.

## 7. Running the Application

Start the components in separate PowerShell terminals.

### Terminal 1: Context Forge Gateway

```powershell
cd mcp-context-forge
.\.venv\Scripts\Activate.ps1
mcpgateway --host 127.0.0.1 --port 4444
```

### Terminal 2: Trello MCP Server

```powershell
cd trello-mcp
.\.venv\Scripts\Activate.ps1
python server.py
```

### Terminal 3: Power BI MCP Server

```powershell
cd powerbi-mcp
.\.venv\Scripts\Activate.ps1
python server.py
```

### Terminal 4: Telegram Bot

From the project root:

```powershell
python telegram_bot.py
```

Ensure both MCP servers are registered with Context Forge before using the bot.

## 8. Data Synchronization

The `sync_tasks.py` script retrieves task information through the Context Forge gateway and updates `data/tasks.csv`.

The Telegram bot automatically executes this script after successful task creation and completion.

Power BI Desktop uses the synchronized CSV as its data source. Its report must be manually refreshed after CSV updates.

## 9. Dashboard KPIs

The Power BI dashboard includes:

- Total Tasks
- Pending Tasks
- In Progress Tasks
- Completed Tasks
- Overdue Tasks
- Completion Rate
- Task Status Distribution

## 10. Testing

The following operations were tested:

- Telegram command processing.
- Trello task creation and listing.
- Duplicate task prevention.
- Task status updates.
- Context Forge tool routing.
- Power BI MCP KPI calculations.
- Automatic CSV synchronization.
- Power BI dashboard refresh.

## 11. Limitations

- Power BI Desktop requires manual refresh after CSV synchronization.
- Power BI MCP calculates KPIs from the synchronized CSV dataset rather than querying the Power BI Desktop model directly.
- The current application uses a local development environment.
- Telegram and external API availability depend on network connectivity.
- Duplicate prevention uses a name check and is not an atomic operation.

## 12. Future Improvements

- Automated Power BI dataset refresh.
- Persistent database integration.
- User authentication and authorization.
- Improved logging and monitoring.
- Additional task management operations.
- Deployment to a cloud environment.

## 13. Conclusion

The project demonstrates how MCP servers and a centralized MCP gateway can connect messaging interfaces with external applications.

It provides a practical implementation of tool routing, task management, data synchronization, and KPI-based reporting using separate MCP servers.
