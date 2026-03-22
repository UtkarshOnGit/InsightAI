import stripe
import time
import os


from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from database.mongo import tenants_collection
from utils.jwt_handler import verify_token


stripe.api_key = os.getenv("STRIPE_API_KEY")
STRIPE_WEBHOOK_SECRET = os.getenv("STRIPE_WEBHOOK_SECRET")

PRICE_ID_SETUP_FEE = os.getenv("PRICE_ID_SETUP_FEE")
PRICE_ID_TOKENS = os.getenv("PRICE_ID_TOKENS")

router = APIRouter(prefix="/billing", tags=["Billing"])
security = HTTPBearer()

def get_current_tenant(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        token = credentials.credentials
        payload = verify_token(token)
        return payload["tenant_id"]
    except:
        raise HTTPException(status_code=401, detail="Invalid token")



@router.post("/create-checkout-session")
async def create_checkout(tenant_id: str = Depends(get_current_tenant)):
    tenant = tenants_collection.find_one({"tenant_id": tenant_id})
    if not tenant:
        raise HTTPException(status_code=404, detail="Tenant not found")

    stripe_cus_id = tenant.get("stripe_customer_id")
    if not stripe_cus_id:
        customer = stripe.Customer.create(
            email=tenant["email"],
            name=tenant["company_name"],
            metadata={"tenant_id": tenant_id}
        )
        stripe_cus_id = customer.id
        tenants_collection.update_one({"_id": tenant["_id"]}, {"$set": {"stripe_customer_id": stripe_cus_id}})

    try:
        session = stripe.checkout.Session.create(
            customer=stripe_cus_id,
            payment_method_types=['card'],
            mode='subscription', 
            line_items=[{'price': PRICE_ID_SETUP_FEE, 'quantity': 1}, {'price': PRICE_ID_TOKENS}],
            success_url='http://localhost:5173/dashboard?payment=success',
            cancel_url='http://localhost:5173/dashboard?payment=cancelled',
        )
        return {"checkout_url": session.url}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/webhook")
async def stripe_webhook(request: Request):
    payload = await request.body()
    sig_header = request.headers.get('stripe-signature')

    try:
        event = stripe.Webhook.construct_event(payload, sig_header, STRIPE_WEBHOOK_SECRET)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid signature")

    # 1. Handle Account Activation & Subscription Item ID storage
    # Inside your stripe_webhook function:
    
    if event['type'] == 'checkout.session.completed':
        session = event['data']['object']
        
        # --- PATH B: Handle the Early Manual Payment ---
        payment_type = session.get('metadata', {}).get('payment_type')
        
        if payment_type == "early_token_pay":
            tenant_id = session.get('metadata').get('tenant_id')
            tokens_paid = int(session.get('metadata').get('tokens_paid'))
            
            # We use $inc with a NEGATIVE number to subtract the paid tokens.
            # Why? If the user chatted while they were entering their credit card, 
            # this ensures we only subtract what they paid for, instead of wiping new usage to 0!
            tenants_collection.update_one(
                {"tenant_id": tenant_id},
                {"$inc": {"tokens_since_last_pay": -tokens_paid}}
            )
            print(f"✅ Deducted {tokens_paid} tokens for Tenant: {tenant_id}")

        # --- Handle the Normal Setup / Activation ---
        elif session.get('mode') == 'subscription': 
            stripe_cus_id = session.get('customer')
            if stripe_cus_id:
                tenants_collection.update_one(
                    {"stripe_customer_id": stripe_cus_id},
                    {"$set": {"account_status": "active"}}
                )
                print(f"✅ Account activated for Stripe Customer: {stripe_cus_id}")




    # 2. Reset local counter on successful payment
    if event['type'] == 'invoice.payment_succeeded':
        invoice = event['data']['object']
        stripe_cus_id = invoice.get('customer')
        if stripe_cus_id:
            tenants_collection.update_one(
                {"stripe_customer_id": stripe_cus_id},
                {"$set": {"tokens_since_last_pay": 0}}
            )

    return {"status": "success"}





@router.post("/simulate-token-usage")
async def simulate_usage(tenant_id: str = Depends(get_current_tenant)):
    tenant = tenants_collection.find_one({"tenant_id": tenant_id})
    sub_item_id = tenant.get("stripe_subscription_item_id")

    if not sub_item_id:
        raise HTTPException(status_code=400, detail="No active subscription item found. Have you completed the $50 setup?")

    amount = 500
    try:
        # 1. Update Stripe
        stripe.SubscriptionItem.create_usage_record(
            sub_item_id,
            quantity=amount,
            timestamp=int(time.time()),
            action='increment'
        )

        # 2. Update Local Database for instant UI feedback
        tenants_collection.update_one(
            {"tenant_id": tenant_id},
            {"$inc": {"tokens_since_last_pay": amount}}
        )

        return {"message": f"Successfully reported {amount} tokens."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))




# @router.post("/pay-early")
# async def pay_early_invoice(tenant_id: str = Depends(get_current_tenant)):
#     tenant = tenants_collection.find_one({"tenant_id": tenant_id})
#     stripe_cus_id = tenant.get("stripe_customer_id")

#     try:
#         invoice = stripe.Invoice.create(
#             customer=stripe_cus_id,
#             pending_invoice_items_behavior='include',
#             auto_advance=True
#         )
#         finalized = stripe.Invoice.finalize_invoice(invoice.id)
#         return {"payment_url": finalized.hosted_invoice_url}
#     except Exception as e:
#         raise HTTPException(status_code=400, detail=str(e))
    



@router.post("/pay-early")
async def pay_early_invoice(tenant_id: str = Depends(get_current_tenant)):
    # 1. Fetch the tenant from YOUR database
    tenant = tenants_collection.find_one({"tenant_id": tenant_id})
    
    # 2. Get the exact unbilled tokens
    unbilled_tokens = tenant.get("tokens_since_last_pay", 0)
    
    # Safety check: Don't let them pay $0
    if unbilled_tokens <= 0:
        raise HTTPException(status_code=400, detail="Your current balance is $0.00. Nothing to pay!")

    # 3. Calculate the cost
    # Stripe requires amounts in CENTS. So $1.00 = 100 cents.
    unit_amount_cents = 100 

    try:
        # 4. Create a ONE-TIME Checkout Session bypassing the "Metered Bucket"
        session = stripe.checkout.Session.create(
            customer=tenant.get("stripe_customer_id"),
            payment_method_types=['card'],
            mode='payment', # This makes it a one-time charge, not a subscription
            line_items=[{
                'price_data': {
                    'currency': 'usd',
                    'product_data': {
                        'name': 'Early AI Token Payment',
                        'description': f'Manual payment for {unbilled_tokens} unbilled AI tokens.'
                    },
                    'unit_amount': unit_amount_cents,
                },
                'quantity': unbilled_tokens,
            }],
            # We pass this metadata so the webhook knows exactly what to do when they pay
            metadata={
                "tenant_id": tenant_id,
                "payment_type": "early_token_pay",
                "tokens_paid": unbilled_tokens 
            },
            success_url='http://localhost:5173/dashboard?payment=success',
            cancel_url='http://localhost:5173/dashboard?payment=cancelled',
        )
        
        # Return the URL to React
        return {"payment_url": session.url}

    except stripe.error.StripeError as e:
        raise HTTPException(status_code=400, detail=str(e))