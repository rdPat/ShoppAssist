# ShopAssist

ShopAssist is a portfolio prototype for ecommerce customer support. A central agent classifies incoming requests and routes them to specialist agents for order support, complaints, and FAQs. Payment-method questions are answered through a deterministic tool. An input guardrail checks requests before the main workflow runs.

## Features

- Central intent routing with specialist handoffs
- Order lookup and cancellation tools with order-ID validation
- Complaint intake flow
- FAQ retrieval from a small local dataset
- Payment-method lookup
- Input guardrail for unrelated and instruction-manipulation requests
- Separate runnable model checks for each agent role

## Architecture

```text
Customer request
       |
CentralSupport
  |       |          |
Orders  Complaints  KnowledgeAssistant
  |
Local mock order store
```

`CentralSupport` handles routing and payment questions. `OrdersAgent` handles status and cancellation. `ComplaintsAgent` starts complaint intake. `KnowledgeAssistant` finds a matching FAQ. Tool functions own the mock data and return structured results.

## Run locally

Requires Python 3.12+ and a Groq API key with access to `openai/gpt-oss-20b`.

```powershell
cd ShopAssist
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
Copy-Item .env.example .env
```

Set `GROQ_API_KEY` in `ShopAssist/.env`, then run:

```powershell
python -m shopassist.agent
```

Run an individual role check from the `ShopAssist` directory:

```powershell
python -m shopassist.test_central_agent
python -m shopassist.test_order_agent
python -m shopassist.test_cancelorder
python -m shopassist.test_complaint_agent
python -m shopassist.test_knowledge_agent
python -m shopassist.test_payment_agent
python -m shopassist.test_guardrail
```

These are live model checks and use API quota. The sample order data and FAQ content are local mock data; these tools do not connect to a store, change real orders, or submit real complaints.

## Project status and limitations

This is a functional agent-routing prototype, not a production customer-support service. Orders are held in memory and reset when the process exits. Complaint intake only returns a mock confirmation. There is no authentication, persistent database, payment processing, or real order-management integration. The guardrail is model-based and cannot guarantee detection of every unsafe request.

Now how you can use it  do as follows---------------

cd shopassist
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
Copy-Item .env.example .env
notepad .env

then 
python -m shopassist.agent
then 
python -m shopassist.test_cancelorder
