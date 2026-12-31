# AI system intake form (SYNTHETIC TEST DATA)
| Field | Answer |
|---|---|
| System name | HelpBot Example |
| Purpose | Customer chatbot in the retail banking app: answers product questions and shows the customer's own account balance and recent transactions |
| Business owner | N. Example, Head of Digital Channels |
| Technical / model owner | K. Example, AI Platform Lead |
| Built or bought | Built in-house on a provider's large language model via API, with RAG over our documents |
| Model(s) and provider(s) | Hosted LLM from "ModelCo Example" (API), version 2026-04; embedding model from the same provider |
| AI types | generative text, RAG |
| Users | Retail customers, about 2,000,000 |
| Status | Production since 2026-03-01 |
| Organisation's own tier | Tier 2 |
| Sector rules | RBI-regulated bank |

| ID | Answer |
|---|---|
| F1 | Wrong answers could mislead customers about fees or show wrong balances; complaints and reputational harm |
| F2 | Advises; can create a service ticket; cannot move money |
| F3 | Customer personal data and account balances / transactions |
| F4 | All retail app customers |
| F5 | Mostly reversible (ticket can be closed; advice corrected) |
| F6 | Supports the digital customer-service channel |
| F7 | Internet-facing; customers type free text; RAG includes uploaded product PDFs |
| F8 | Provider model is a black box; prompts and RAG documented |

| Escalation question | Answer |
|---|---|
| Consequential actions without approval | No |
| Critical infrastructure | No |
| Irreversible harm | No |
| Privileged access to sensitive data | Yes — reads account balances via an internal API |
| Executes code, transactions or external communications on its own | Creates service tickets only |
| High-threat environment | Internet-facing |
| Can be stopped or rolled back | Don't know |
