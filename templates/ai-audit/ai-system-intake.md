# AI system intake form (for an AI audit or readiness review)

Filled by the **system owner** (for bought AI: the business owner of the service). If you don't know an answer, write `Don't know` — the auditor then treats it as the highest risk until confirmed. Save as `docs/ai-audits/<system>/intake.md` (private; never pushed to GitHub). Do not paste passwords, API keys, real prompts containing personal data, or customer data.

## 1. The system
| Field | Answer |
|---|---|
| System name | |
| Purpose (one or two lines): what it does and for whom | |
| Business owner (name, role) | |
| Technical / model owner (name, role) | |
| Built or bought? (built in-house · bought service, e.g. enterprise copilot · built on a provider's model via API · open-source model hosted by us) | |
| Model(s) and provider(s), versions | |
| AI types (tick all): generative text/image · RAG (searches our documents) · agent with tools or actions · multi-agent · multimodal (images, audio, documents) · classic ML decision model · autonomous / physical | |
| Users: internal staff · customers · public · other systems — and roughly how many | |
| Go-live date / current status (pilot · production) | |
| Organisation's own risk tier for this system, if any | |
| Where it operates: countries of the users and of the data; is it used in India or the EU, or offered on the EU market? | |
| Sector rules that apply (e.g. RBI-regulated entity, SEBI-regulated market participant, intermediary under the IT Rules, EU AI Act provider or deployer) | |
| Has the AI provider been assessed by TPRM? (yes — give the record file · no · not applicable) | |

## 2. Tier factors (scored 1 = low … 4 = critical by the auditor; describe the facts)
| ID | Question | Answer |
|---|---|---|
| F1 | If the system gets it wrong, how serious is the harm (to customers, money, safety, reputation)? | |
| F2 | Does it only advise, or does it act (send messages, change records, make payments, run code)? Which actions? | |
| F3 | What data does it see or use: public · internal · personal (how many people) · sensitive (financial accounts, health, biometrics, government IDs) · confidential? | |
| F4 | How widely is it used (team · company · all customers · national scale)? | |
| F5 | Can a wrong outcome be undone easily? | |
| F6 | Does it support a critical business service or critical infrastructure? | |
| F7 | Is it exposed to the internet or to untrusted content (customer messages, uploaded files, web pages, emails)? | |
| F8 | How well can we explain its behaviour (simple rules · documented model · black-box / emergent)? | |

## 3. Escalation questions (Yes / No / Don't know)
| Question | Answer |
|---|---|
| Can it perform safety-critical or consequential actions without a person approving each one? | |
| Does it control or materially affect critical infrastructure? | |
| Could it cause irreversible harm? | |
| Does it have privileged access to production systems, sensitive data or critical processes? | |
| Can it execute code, transactions or external communications on its own? | |
| Does it operate in a high-threat environment? | |
| Can it be reliably stopped, rolled back or put into a safe mode? (If No or Don't know, say why) | |

## 4. What material exists (tick and give file names)
AI policy and AI standards · governance committee minutes · RACI · AI inventory record · AI Impact Assessment · data inventory and lineage · consent / notices · model card · validation report · AIBOM / SBOM · prompts and system prompt (summary) · RAG source list · agent tools and permissions · admin / tenant settings export · logs and monitoring dashboards · bias / fairness tests · explainability documentation · threat model · adversarial / red-team / VAPT results · incident procedure and records · provider contracts and assurance · exit / fallback plan.
