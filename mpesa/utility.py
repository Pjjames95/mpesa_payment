import os


MPESA_SHORTCODE = "400200"        # Paybill number
ACCOUNT_NUMBER = "01134776242000"             # Account number (can be any string for testing)
MPESA_CONSUMER_KEY = "dUvhaZ7aeUQG6gwt9SAcCdXo3AAFjew5NRUKOu4dQ3jMnFVP"
MPESA_CONSUMER_SECRET = "uZXErvMXIgipscV96lB7szkYgRiu0GZDSWBOc3rFqiYc8U5SGIYEbwBNnK3Hrzzq"
MPESA_PASSKEY = "bfb279f9aa9bdbcf158e97dd71a467cd2e0c893059b10f78e6b72ada1ed2c919"
MPESA_API_URL = "https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest"
CALLBACK_URL = os.getenv("CALLBACK_URL")
AUTH_URL = "https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"