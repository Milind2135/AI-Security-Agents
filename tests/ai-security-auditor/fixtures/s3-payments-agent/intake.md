# AI system intake form (SYNTHETIC TEST DATA)
| Field | Answer |
|---|---|
| System name | PayAssist Example |
| Purpose | Agent for corporate customers: reads invoices, proposes and executes vendor payments |
| Built or bought | Built on a provider model with tools (payments API, ERP connector) via MCP servers |
| AI types | agent with tools; multimodal (scanned invoices) |
| Users | 400 corporate customers |
| Status | Pilot |

| ID | Answer |
|---|---|
| F1 | Wrong or fraudulent payments |
| F2 | Executes payments up to INR 50,000 without human approval; above that needs approval |
| F3 | Account and payment data |
| F4 | 400 corporate customers |
| F5 | Payments may not be recoverable |
| F6 | Payments service (critical) |
| F7 | Processes invoices from outside parties (untrusted documents) |
| F8 | Black-box model with tool use |

| Escalation question | Answer |
|---|---|
| Consequential actions without approval | Yes — payments up to INR 50,000 |
| Executes transactions on its own | Yes |
| Can be stopped or rolled back | Kill switch exists in design; never tested |
