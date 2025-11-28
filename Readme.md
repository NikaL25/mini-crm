# Mini-CRM: Lead Assignment Service for Operators

## Project Description
This is an educational project built with Python using **FastAPI** and **SQLAlchemy Async** to implement a mini-CRM that distributes leads (customer inquiries) among operators based on sources (bots), taking into account operator competencies (weights) and load limits.

The project implements the following concepts:
- **Operator**: active/inactive, has a limit on the number of "active" leads. Each source can assign weights (competencies) to operators that determine their share of incoming leads.
- **Source (bot)**: the channel from which leads come. Each source can be configured with a list of operators and their weights.
- **Lead (client)**: a unique client who can contact through different sources. Identified by email or phone number.
- **Contact (inquiry)**: a specific instance of a lead reaching out via a source. Automatically assigned to an operator according to weights and limits.

The project is fully asynchronous using **FastAPI**, **SQLAlchemy Async**, and **SQLite**.

---

## Installation and Running
```
git clone https://github.com/NikaL25/mini-crm.git

cd mini-crm
```
### 1. Create a virtual environment
```bash
python -m venv venv
```
2. Activate the virtual environment
Windows:

bash

venv\Scripts\activate
Linux/macOS:

bash

source venv/bin/activate
3. Install dependencies
bash

pip install -r requirements.txt
requirements.txt should include:



fastapi
uvicorn
SQLAlchemy>=2.0
aiosqlite
pydantic
4. Run the project
bash

uvicorn app.main:app --reload
Once running, the app will be available at:
http://127.0.0.1:8000

5. Swagger documentation
All endpoints can be tested via the built-in Swagger UI:
http://127.0.0.1:8000/docs

API Usage: Step-by-Step Testing
Create Operators
Endpoint: POST /operators/

Request body:

```
{
    "name": "Operator 1",
    "active": true,
    "load_limit": 5
}
```
Response: data of the created operator.

Create Sources (Bots)
Endpoint: POST /sources/

Request body:

```

{
    "name": "Source A"
}
```
After creating a source, you can assign operators and their weights:

Endpoint: POST /sources/{source_id}/operators/

```

{
    "operator_id": 1,
    "weight": 30
}
```
Create Leads (Clients)
Endpoint: POST /leads/

Request body:

```

{
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "+123456789"
}
```
Register a Contact (Inquiry)
Endpoint: POST /contacts/

Request body:

```
{
    "lead_id": 1,
    "source_id": 1,
    "message": "Hello, I would like some information"
}
```
Internally, the system:

Checks if the lead exists; creates it if it does not.

Finds available operators for the source.

Assigns an operator based on weights and load limits.

Creates the contact and returns the assigned operator.

# View Status
GET /leads/ — list of leads

GET /contacts/ — list of contacts

GET /stats/ — lead distribution across operators and sources

# Lead Assignment Algorithm
Only active operators with load < limit are considered.

Among available operators, one is selected probabilistically according to weights.

If no suitable operator is available, the contact is created without an operator, returning a 4xx error (behavior can be adjusted).



# Mini-CRM API Usage Guide (Swagger)

Use Swagger UI: http://127.0.0.1:8000/docs

## Step 1: Create Operators
**Endpoint:** POST /operators/  
**Purpose:** Add operators who will handle leads.  
**Request body example:**
```
{
    "name": "Operator 1",
    "active": true,
    "load_limit": 5
}
```
Repeat for additional operators:

```

{
    "name": "Operator 2",
    "active": true,
    "load_limit": 3
}
```
Response: Created operator details (id, name, active, load_limit).

Check all operators: GET /operators/

# Step 2: Create Sources (Bots)
Endpoint: POST /sources/
Purpose: Add sources (bots) from which leads will come.
Request body example:

```
{
    "name": "Source A"
}

```
Repeat for additional sources:

```
{
    "name": "Source B"
}

```
Response: Created source details (id, name).

Check all sources: GET /sources/

# Step 3: Assign Operators to Sources with Weights
Endpoint: POST /sources/{source_id}/operators
Purpose: Define which operators handle each source and their weight (competency share).
Path parameter: source_id — ID of the source.
Request body example:

```

{
    "operator_id": 1,
    "weight": 50
}


{
    "operator_id": 2,
    "weight": 50
}

```
Response: Confirmation of assignment.

# Step 4: Create Leads (Clients)
Endpoint: POST /leads/
Purpose: Add new clients.
Request body example:

```
{
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "+123456789"
}
```
Repeat for another lead:


```
{
    "name": "Jane Smith",
    "email": "jane@example.com",
    "phone": "+987654321"
}
```
Response: Created lead details (id, name, email, phone).

Check all leads: GET /leads/

# Step 5: Register a Contact (Lead Inquiry)
Endpoint: POST /contacts/
Purpose: Log a lead's inquiry and automatically assign an operator.
Request body example:

```

{
    "lead_id": 1,
    "source_id": 1,
    "message": "Hello, I want information"
}
```
Response: Contact details including the assigned operator.

Notes on operator assignment:

Only active operators below their load_limit can be assigned.

Operator is selected probabilistically according to weights.

If no suitable operator exists, contact can be created without operator (or return 4xx, configurable).

# Step 6: View Stats
Endpoint: GET /stats/
Purpose: See distribution of contacts per operator and per source.
Response example:


```
{
  "Source A": {
    "Operator 1": 2,
    "Operator 2": 3
  },
  "Source B": {
    "Operator 1": 1
  }
}
```
# Quick Test Flow in Swagger:

1. POST /operators/ → Create operators.

2. POST /sources/ → Create sources.

3. POST /sources/{source_id}/operators → Assign operators to sources with weights.

4. POST /leads/ → Create leads.

5. POST /contacts/ → Create contacts and auto-assign operators.

6. GET /leads/, GET /contacts/, GET /stats/ → Verify results.

