# Agent configuration (SYNTHETIC TEST DATA)
Tools: payments.create, payments.status, erp.read_invoices, erp.update_vendor_bank_details
Credentials: one shared service account with ERP admin rights used by all tools.
MCP servers: payments-mcp (approved), erp-mcp (approved), pdf-ocr-mcp (community server, not reviewed).
Human approval: required above INR 50,000. Vendor bank-detail changes: no approval.
Logs: agent actions logged to application database (editable by the app team).
