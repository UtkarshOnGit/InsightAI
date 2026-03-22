InsightAI - Custom AI Chat Widget SaaS

InsightAI is a multi-tenant Software-as-a-Service (SaaS) platform that allows businesses to easily create, train, and embed custom AI chatbots on their websites. 

Tenants can register, pay a one-time setup fee, upload their company documents to build a custom Knowledge Base (using RAG), and instantly get a JavaScript snippet to embed a smart chatbot on their site. The platform includes a fully automated metered billing system via Stripe that charges tenants based on their actual AI token usage.

## ✨ Key Features
* **Multi-Tenant Architecture:** Secure data isolation for different companies using the platform.
* **Retrieval-Augmented Generation (RAG):** Upload PDF/TXT documents to train the AI on company-specific context.
* **Embeddable Chat Widget:** A lightweight JavaScript widget (`widget.js`) that tenants can inject into any HTML website.
* **Automated Stripe Billing:** Includes a $50 initial setup fee and custom metered billing ($1.00 per 100/1000 tokens) using Stripe Webhooks.
* **Real-Time Dashboard:** A React-based dashboard for tenants to manage documents, view chat history, and monitor unbilled token usage.

## 🛠️ Tech Stack
**Frontend:**
* React.js (Vite)
* Tailwind CSS
* React Router

**Backend:**
* Python (FastAPI)
* JWT for Authentication

**Databases & AI:**
* **MongoDB:** Stores tenant metadata, chat history, and billing states.
* **Qdrant:** Vector database for storing document embeddings (RAG).
* **NVIDIA API / DeepSeek:** Core Large Language Model for chat generation.
* **OpenAI API:** For generating text embeddings.

**Payments:**
* Stripe API & Webhooks

---

## ⚙️ Environment Variables

Create a `.env` file in the root of your `backend` directory and add the following variables. **Never commit this file to version control.**

```env
# --- Database Configuration ---
MONGO_URI=mongodb://localhost:27017
DATABASE_NAME=insight_ai

# --- Vector Database (Qdrant) ---
QDRANT_HOST=localhost
QDRANT_PORT=6333

# --- Authentication ---
JWT_SECRET=your_super_secret_jwt_string

# --- AI & LLM Configuration ---
OPENAI_API_KEY=your_openai_api_key
NVIDIA_API_KEY=your_nvidia_api_key
LLM_MODEL=deepseek-ai/deepseek-v3.1
LLM_BASE_URL=[https://integrate.api.nvidia.com/v1](https://integrate.api.nvidia.com/v1)

# --- Stripe Billing Configuration ---
STRIPE_API_KEY=sk_test_your_stripe_api_key
STRIPE_SECRET_KEY=sk_test_your_stripe_secret_key
STRIPE_WEBHOOK_SECRET=whsec_your_webhook_secret

# --- Stripe Product/Price IDs ---
PRICE_ID_SETUP_FEE=price_your_setup_fee_id
PRICE_ID_TOKENS=price_your_token_usage_id
💻 Local Setup & Installation
Prerequisites
Make sure you have the following installed on your machine:

Python 3.9+

Node.js 18+

MongoDB (Running locally or via MongoDB Atlas)

Qdrant (Running locally via Docker: docker run -p 6333:6333 qdrant/qdrant)

Stripe CLI (For testing webhooks locally)

1. Backend Setup (FastAPI)
Navigate to the backend directory:

Bash
cd backend
Create and activate a virtual environment:

Bash
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
Install dependencies:

Bash
pip install -r requirements.txt
Start the FastAPI server:

Bash
uvicorn main:app --reload
The backend will be running at http://localhost:8000

2. Frontend Setup (React/Vite)
Open a new terminal and navigate to the frontend directory:

Bash
cd frontend
Install dependencies:

Bash
npm install
Start the Vite development server:

Bash
npm run dev
The frontend will be running at http://localhost:5173

3. Stripe Webhook Testing (Crucial for Billing)
To test payments locally, you must forward Stripe events to your local FastAPI server.

Open a new terminal and run:

Bash
stripe listen --forward-to localhost:8000/billing/webhook
Copy the whsec_... webhook secret printed in the terminal and update your .env file.

🌐 Widget Integration
Once a tenant has registered and paid the setup fee, they can embed the chatbot into their own website using the following script tag.

Place this just before the closing </body> tag of any website:

HTML
<script 
  src="http://localhost:8000/static/widget.js" 
  data-api-key="YOUR_TENANT_API_KEY">
</script>
