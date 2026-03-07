The mpesa_payment operates in a couple of views: the views to redirect(default page, the rest as according to view or transaction status),
the stk_push(creates an access_token for authorisation, takes in the payload, and requests a json response), waiting_page(keeps checking the status of the transaction
using the response from check_status view to redirect the user from the waiting page to the respective page as of the transaction's status), callback(gets the response data
 and checks if its correct json( if correct, it checks the result_code of the transaction(either 1, 0 or 1032)and prforms different ops as of the result_code
 ), check_status( keeps checking the status of a transaction and communicating it to the waiting_page view for a redirect(status is either 404, 200 or 400), 
 the last views are for the rest of the pages for the different status of the transaction(payment_success, payment_failed, payment_cancelled).
Full functionalities, for testing( use the sandbox link provided by Daraja API documentation) and for production, remember to change the url into a production link provided also br Daraja API.
The environments to be included in either the .env file or the utility.py file are
EMAIL_HOST_USER
EMAIL_HOST_PASSWORD
CALLBACK_URL
MPESA_SHORTCODE
MPESA_CONSUMER_KEY
MPESA_CONSUMER_SECRET 
MPESA_PASSKEY
MPESA_API_URL
AUTH_URL 
If in testing you are using ngrok or cladflared, remember to change the url everytime you restart your server as well allowing them in your ALLOWED_HOSTS, CSRF_ALLOWED_HOSTS and the CORS_ALLOWED_HOSTS.
Remember to also nclude your file containing the environments into a .gitignore file during commit for security purposes.
HAPPY CODING TO Y'ALL.
