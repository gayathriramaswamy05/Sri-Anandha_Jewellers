# Sri Anandha Jewellers

South Indian Traditional Jewellery E-Commerce Website.

## Project Features
- Customer Registration and Login
- Jewellery Collections
- Shopping Cart
- Wishlist
- Jewellery Knowledge Quiz
- 10% Discount Coupon
- Checkout and Order Placement
- Admin Dashboard

## Technologies Used
- Python
- Flask
- HTML, CSS, JavaScript
- AWS EC2
- Amazon DynamoDB
- Amazon SNS
- Boto3

## Project Description
An online platform to explore and shop traditional South Indian bridal jewellery.
**1. Connect to EC2 instance**
```bash
ssh -i "jewellery-server-key.pem" ec2-user@16.4.17.223
```

**2. Navigate to project directory**
```bash
cd ~/Sri-Anandha_Jewellers/Sri_Anandha_Jewellers
```

**3. Clone the GitHub repository**
```bash
git clone https://github.com/gayathriramaswamy05/Sri-Anandha_Jewellers.git
```

**4. Create and activate Python virtual environment**
```bash
python3 -m venv venv
source venv/bin/activate
```

**5. Install project dependencies**
```bash
pip install -r requirements.txt
```

**6. Run Flask application using Gunicorn**
```bash
gunicorn --workers 1 --bind 127.0.0.1:8000 app:app
```

**7. Configure and restart Nginx**
```bash
sudo nginx -t
sudo systemctl restart nginx
```

**8. Verify application**
```bash
curl -I http://127.0.0.1:8000
curl -I http://16.4.17.223
```
