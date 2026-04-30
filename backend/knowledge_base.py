"""
E-commerce FAQ Knowledge Base
Contains structured FAQ data covering orders, shipping, returns, payments, and products.
"""

FAQ_DATA = [
    # === ORDERS ===
    {
        "category": "Orders",
        "question": "How do I place an order?",
        "answer": "To place an order, browse our products, add items to your cart, and proceed to checkout. You'll need to provide your shipping address and payment details. Once confirmed, you'll receive an order confirmation email with your order number."
    },
    {
        "category": "Orders",
        "question": "How can I track my order?",
        "answer": "You can track your order by logging into your account and visiting the 'My Orders' section. Click on the specific order to see real-time tracking information. You'll also receive tracking updates via email and SMS once your order ships."
    },
    {
        "category": "Orders",
        "question": "Can I modify or cancel my order after placing it?",
        "answer": "You can modify or cancel your order within 1 hour of placing it. Go to 'My Orders', select the order, and click 'Modify' or 'Cancel'. After 1 hour, the order enters processing and cannot be changed. Contact our support team for urgent requests."
    },
    {
        "category": "Orders",
        "question": "What happens if an item in my order is out of stock?",
        "answer": "If an item becomes unavailable after you place your order, we'll notify you immediately via email. You can choose to wait for a restock (usually 5-7 business days), select an alternative product, or receive a full refund for that item."
    },
    {
        "category": "Orders",
        "question": "Is there a minimum order amount?",
        "answer": "There is no minimum order amount. However, orders under $35 will incur a standard shipping fee of $5.99. Orders of $35 or more qualify for free standard shipping."
    },
    {
        "category": "Orders",
        "question": "Can I combine multiple orders into one shipment?",
        "answer": "Unfortunately, once orders are placed separately, they cannot be combined. Each order is processed independently. To save on shipping, we recommend adding all desired items to your cart before checking out."
    },

    # === SHIPPING ===
    {
        "category": "Shipping",
        "question": "What are the shipping options and costs?",
        "answer": "We offer three shipping options: Standard Shipping (5-7 business days, free on orders over $35, otherwise $5.99), Express Shipping (2-3 business days, $12.99), and Next-Day Shipping (1 business day, $24.99). All times are estimates from the date of shipment."
    },
    {
        "category": "Shipping",
        "question": "Do you ship internationally?",
        "answer": "Yes, we ship to over 50 countries worldwide. International shipping costs vary by destination and package weight, typically ranging from $15-$45. Delivery takes 7-21 business days. Please note that customs duties and taxes are the responsibility of the recipient."
    },
    {
        "category": "Shipping",
        "question": "My package shows delivered but I haven't received it. What should I do?",
        "answer": "First, check with neighbors or your building's front desk. Sometimes packages are left in a safe place. Wait 24 hours as tracking can update before actual delivery. If still not found, contact our support team with your order number and we'll file a claim with the carrier."
    },
    {
        "category": "Shipping",
        "question": "Can I change my shipping address after placing an order?",
        "answer": "You can change your shipping address within 1 hour of placing the order by going to 'My Orders' and editing the delivery details. After that window, contact our support team immediately — we may be able to update it if the order hasn't shipped yet."
    },
    {
        "category": "Shipping",
        "question": "Do you offer same-day delivery?",
        "answer": "Same-day delivery is available in select metropolitan areas for orders placed before 12 PM local time. Check availability at checkout by entering your zip code. Same-day delivery costs $29.99 and is available for items marked with the 'Same-Day Eligible' badge."
    },
    {
        "category": "Shipping",
        "question": "What carriers do you use for shipping?",
        "answer": "We partner with major carriers including FedEx, UPS, USPS, and DHL for international shipments. The carrier is selected based on your location and chosen shipping speed. You'll receive the specific carrier and tracking information once your order ships."
    },

    # === RETURNS & REFUNDS ===
    {
        "category": "Returns & Refunds",
        "question": "What is your return policy?",
        "answer": "We offer a 30-day return policy for most items. Products must be unused, in original packaging, and with all tags attached. To start a return, go to 'My Orders', select the item, and click 'Return Item'. You'll receive a prepaid return label via email."
    },
    {
        "category": "Returns & Refunds",
        "question": "How long does it take to get a refund?",
        "answer": "Once we receive your returned item, it takes 2-3 business days to inspect and process. Refunds are issued to your original payment method within 5-7 business days after processing. Credit card refunds may take an additional 1-2 billing cycles to appear on your statement."
    },
    {
        "category": "Returns & Refunds",
        "question": "Can I exchange an item instead of returning it?",
        "answer": "Yes! During the return process, select 'Exchange' instead of 'Refund'. Choose the new size, color, or variant you'd like. The exchange item ships as soon as we receive your return. If the new item costs more, you'll be charged the difference."
    },
    {
        "category": "Returns & Refunds",
        "question": "Are there items that cannot be returned?",
        "answer": "Yes, the following items are final sale and cannot be returned: personalized/customized products, intimate apparel, swimwear, pierced jewelry, gift cards, and items marked as 'Final Sale'. Damaged or defective items in these categories can still be returned."
    },
    {
        "category": "Returns & Refunds",
        "question": "Who pays for return shipping?",
        "answer": "For standard returns, we provide a free prepaid return label. If you're returning due to our error (wrong item, defective product), we cover expedited return shipping. International returns require the customer to cover shipping costs unless the return is due to our error."
    },
    {
        "category": "Returns & Refunds",
        "question": "I received a damaged or defective item. What should I do?",
        "answer": "We're sorry about that! Contact our support team within 48 hours of delivery with photos of the damage. We'll send a replacement immediately at no cost, or issue a full refund including original shipping charges. You may keep or dispose of the damaged item."
    },

    # === PAYMENTS ===
    {
        "category": "Payments",
        "question": "What payment methods do you accept?",
        "answer": "We accept Visa, Mastercard, American Express, Discover, PayPal, Apple Pay, Google Pay, and Shop Pay. We also offer Buy Now, Pay Later options through Klarna and Afterpay, allowing you to split payments into 4 interest-free installments."
    },
    {
        "category": "Payments",
        "question": "Is my payment information secure?",
        "answer": "Absolutely. We use 256-bit SSL encryption and are PCI DSS Level 1 compliant. We never store your full credit card details on our servers. All transactions are processed through secure payment gateways. We also support 3D Secure authentication for added protection."
    },
    {
        "category": "Payments",
        "question": "Can I use multiple payment methods for one order?",
        "answer": "Yes, you can split payment between a gift card and one other payment method (credit card, PayPal, etc.). At checkout, apply your gift card first, and the remaining balance will be charged to your selected payment method."
    },
    {
        "category": "Payments",
        "question": "Do you offer gift cards?",
        "answer": "Yes! We offer digital gift cards in denominations of $25, $50, $75, $100, and $200. Gift cards are delivered via email and never expire. You can also check your gift card balance anytime on our website under 'Gift Card Balance'."
    },
    {
        "category": "Payments",
        "question": "Why was my payment declined?",
        "answer": "Common reasons include insufficient funds, incorrect card details, expired card, or your bank flagging the transaction. Please verify your information and try again. If the issue persists, contact your bank directly or try an alternative payment method."
    },
    {
        "category": "Payments",
        "question": "How does Buy Now, Pay Later work?",
        "answer": "With Klarna or Afterpay, you can split your purchase into 4 equal interest-free payments. The first payment is due at checkout, and the remaining 3 are automatically charged every 2 weeks. No interest or fees if you pay on time. Available on orders between $35 and $1,000."
    },

    # === PRODUCTS ===
    {
        "category": "Products",
        "question": "How do I find the right size?",
        "answer": "Each product page has a 'Size Guide' button that shows detailed measurements. We recommend measuring yourself and comparing to our size chart. If you're between sizes, we generally recommend sizing up. You can also use our virtual try-on feature for select items."
    },
    {
        "category": "Products",
        "question": "Are your products authentic?",
        "answer": "Yes, 100%. We source all products directly from authorized manufacturers and brand partners. Every item comes with an authenticity guarantee. If you ever suspect a product isn't genuine, contact us and we'll verify it immediately with a full refund if necessary."
    },
    {
        "category": "Products",
        "question": "How do I know if an item will be restocked?",
        "answer": "On out-of-stock product pages, you'll see a 'Notify Me' button. Enter your email to receive an alert when the item is back. Popular items are typically restocked within 2-4 weeks. Limited edition items may not be restocked."
    },
    {
        "category": "Products",
        "question": "Do you offer price matching?",
        "answer": "Yes, we offer price matching within 14 days of purchase. If you find the same item at a lower price from an authorized retailer, contact our support team with proof of the lower price. We'll refund the difference. This doesn't apply to marketplace sellers, clearance items, or flash sales."
    },
    {
        "category": "Products",
        "question": "Can I leave a product review?",
        "answer": "Absolutely! After receiving your order, you'll get an email inviting you to review your purchase. You can also go to the product page and click 'Write a Review'. Include photos for a more helpful review. Verified purchase reviews are highlighted for other customers."
    },

    # === ACCOUNT ===
    {
        "category": "Account",
        "question": "How do I create an account?",
        "answer": "Click 'Sign Up' at the top of our website. You can register with your email address or sign in with Google, Apple, or Facebook. Creating an account lets you track orders, save addresses, create wishlists, and earn rewards points on every purchase."
    },
    {
        "category": "Account",
        "question": "I forgot my password. How do I reset it?",
        "answer": "Click 'Sign In', then 'Forgot Password'. Enter your registered email address and we'll send a password reset link within minutes. The link expires after 24 hours. If you don't receive the email, check your spam folder or contact support."
    },
    {
        "category": "Account",
        "question": "How do I delete my account?",
        "answer": "Go to 'Account Settings' and scroll to 'Delete Account'. You'll need to confirm your password. Please note that account deletion is permanent — all order history, saved addresses, wishlist items, and reward points will be lost. Active orders will still be fulfilled."
    },

    # === PROMOTIONS & DISCOUNTS ===
    {
        "category": "Promotions",
        "question": "How do I apply a promo code?",
        "answer": "At checkout, you'll see a 'Promo Code' field below your order summary. Enter the code and click 'Apply'. The discount will be reflected in your total. Only one promo code can be used per order. Promo codes cannot be combined with other offers unless stated otherwise."
    },
    {
        "category": "Promotions",
        "question": "Do you have a loyalty or rewards program?",
        "answer": "Yes! Our ShopRewards program lets you earn 1 point per dollar spent. Accumulate 100 points to unlock a $10 reward. Silver members (500+ points) get free shipping on all orders. Gold members (1,000+ points) get early access to sales and exclusive discounts."
    },
    {
        "category": "Promotions",
        "question": "When is your next sale?",
        "answer": "We run major sales during Black Friday, Cyber Monday, Summer Sale (July), and End of Season Sales (January and July). Sign up for our newsletter to get early access and exclusive member-only deals. Flash sales happen weekly — follow us on social media for announcements."
    },
]


def get_all_faqs():
    """Return all FAQ entries."""
    return FAQ_DATA


def get_faq_chunks():
    """
    Convert FAQ data into chunks suitable for embedding and retrieval.
    Each chunk combines the question and answer for better context.
    """
    chunks = []
    for i, faq in enumerate(FAQ_DATA):
        chunk_text = f"Category: {faq['category']}\nQuestion: {faq['question']}\nAnswer: {faq['answer']}"
        chunks.append({
            "id": i,
            "text": chunk_text,
            "category": faq["category"],
            "question": faq["question"],
            "answer": faq["answer"],
        })
    return chunks


def get_categories():
    """Return unique categories."""
    return list(set(faq["category"] for faq in FAQ_DATA))
