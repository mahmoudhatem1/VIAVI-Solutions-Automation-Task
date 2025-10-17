import random, string, time
DEMO_URL = "https://demo.prestashop.com/"
IFRAME_ID = "framelive"

TERMS_TEXT = "I agree to the terms and conditions"
PRIVACY_TEXT = "Customer data privacy"

def rand_email(prefix="qa"):
    suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=7))
    return f"{prefix}.{suffix}@example.com"
