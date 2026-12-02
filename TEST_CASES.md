# Test Cases and Validation Report
## Mini MCP-Based Command Centre

### 1. Objective

To validate Telegram command processing, MCP gateway routing, Trello task operations, Power BI reporting, and automatic CSV synchronization.

### 2. Test Environment

| Component | Configuration |
|---|---|
| Operating System | Windows 11 |
| Python | Python 3.12 |
| Messaging Platform | Telegram |
| MCP Gateway | IBM MCP Context Forge |
| Task Management | Trello MCP |
| Reporting | Power BI MCP |
| Dashboard | Power BI Desktop |
| Data Source | CSV |

### 3. Functional Test Cases

| Test ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC-01 | Send `/list` | Display Trello tasks | All 11 tasks displayed | PASS |
| TC-02 | Send `/create Task name` | Create a Trello task | Task created successfully | PASS |
| TC-03 | Create an existing task name | Prevent duplicate creation | Duplicate detected | PASS |
| TC-04 | Send `/complete CARD_ID` | Mark task as completed | Task marked completed | PASS |
| TC-05 | Send `/summary` | Display task KPIs | KPI summary displayed | PASS |
| TC-06 | Create a task through Telegram | Update CSV automatically | CSV synchronization completed | PASS |
| TC-07 | Complete a task through Telegram | Update CSV automatically | Updated status synchronized | PASS |
| TC-08 | Refresh Power BI Desktop | Display latest CSV data | Dashboard updated successfully | PASS |
| TC-09 | Stop Context Forge and send a command | Handle gateway failure | Bot returned an error without crashing | PASS |

### 4. Dashboard Validation

The dashboard was validated with the following dataset:

| KPI | Verified Value |
|---|---:|
| Total Tasks | 11 |
| Pending | 7 |
| In Progress | 1 |
| Completed | 3 |
| Overdue | 0 |
| Completion Rate | 27.27% |

### 5. Synchronization Validation

The synchronization process was tested by creating and completing tasks through Telegram.

Observed behavior:

1. Telegram command initiated a task operation.
2. The Python bot called the relevant MCP tool through Context Forge.
3. Following a successful operation, the synchronization script executed.
4. The script retrieved task information through Context Forge.
5. The CSV file was updated.
6. Power BI Desktop displayed the updated information after manual refresh.

**Refresh method:** Automatic Trello-to-CSV synchronization, followed by manual Power BI Desktop refresh.

**Latency:** Record the measured synchronization duration using actual timestamps from a controlled test. Do not treat the entire manual Power BI refresh interval as automatic synchronization latency.

### 6. Known Limitations

- Power BI Desktop refresh is manual.
- Reporting MCP tools calculate KPIs using the synchronized CSV file.
- Duplicate prevention is based on task-name comparison.
- The current setup runs locally.

### 7. Conclusion

The functional tests demonstrate that Telegram commands can be routed through IBM MCP Context Forge to separate MCP servers for Trello task management and reporting.

The project also demonstrates automatic CSV synchronization and Power BI dashboard validation using synchronized task data.

