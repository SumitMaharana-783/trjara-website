from django.core.mail import EmailMessage
from django.conf import settings

def render_email_html(title, intro, fields):
    table_rows = ''.join(
        f'<tr><td><strong>{label}:</strong></td><td>{value}</td></tr>'
        for label, value in fields.items()
    )

    return f"""
    <html>
    <head>
      <meta charset=\"UTF-8\">
      <style>
        body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #f4f6f8; margin: 0; padding: 20px; }}
        .email-container {{ max-width: 600px; margin: auto; background-color: #ffffff; border-radius: 10px; box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05); overflow: hidden; }}
        .header {{ background-color: #C84228; padding: 20px; text-align: center; color: white; }}
        .header h1 {{ margin: 0; font-size: 24px; }}
        .content {{ padding: 30px; color: #333333; }}
        .content p {{ margin-bottom: 16px; line-height: 1.6; }}
        table {{ width: 100%; border-collapse: collapse; margin-top: 20px; }}
        td {{ padding: 8px 4px; border-bottom: 1px solid #eee; }}
        .footer {{ background-color: #f0f0f0; padding: 15px; text-align: center; font-size: 12px; color: #666666; }}
      </style>
    </head>
    <body>
      <div class=\"email-container\">
        <div class=\"header\">
          <h1>{title}</h1>
        </div>
        <div class=\"content\">
          <p>{intro}</p>
          <table>{table_rows}</table>
          <p>Thank you,<br><strong>Aditya Raj</strong></p>
        </div>
        <div class=\"footer\">
          This is an auto-generated message from the trjara.com<br>
          Managed and developed by <a href=\"https://beginningsolutions.in/\" target=\"_blank\"><strong>Beginning Solutions</strong></a>.
        </div>
      </div>
    </body>
    </html>
    """

def send_html_email(subject, html):
    email = EmailMessage(subject, html, settings.DEFAULT_FROM_EMAIL, [settings.DEFAULT_FROM_EMAIL])
    email.content_subtype = "html"
    email.send()

def send_contact_email(data):
    html = render_email_html(
        "New Contact Message",
        f"Hello Aditya, you have received a new contact message from <strong>{data['name']}</strong>.",
        {
            "Name": data['name'],
            "Email": f"<a href='mailto:{data['email']}'>{data['email']}</a>",
            "Phone": f"<a href='tel:+91{data['phone']}'>+91 {data['phone']}</a>",
            "Message": data['message']
        }
    )
    send_html_email("Contact Form Submission - Trjara", html)

def send_delivery_partner_email(data):
    html = render_email_html(
        "Delivery Partner Application",
        f"Hello Aditya, A new delivery partner application was submitted by <strong>{data['name']}</strong>.",
        {
            "Name": data['name'],
            "Email": f"<a href='mailto:{data['email']}'>{data['email']}</a>",
            "Phone": f"<a href='tel:+91{data['phone']}'>+91 {data['phone']}</a>",
            "Gender": data['gender'],
            "DOB": data['dob'],
            "Address": data['address'],
            "City": data['city'],
            "Pincode": data['pincode'],
            "Has License": data['has_license'],
            "Vehicle": data['vehicle']
        }
    )
    send_html_email("New Delivery Partner Application - Trjara", html)

def send_shop_owner_email(data):
    html = render_email_html(
        "Shop Owner Application",
        f"Hello Aditya, A new shop owner application was submitted by <strong>{data['name']}</strong>.",
        {
            "Name": data['name'],
            "Email": f"<a href='mailto:{data['email']}'>{data['email']}</a>",
            "Phone": f"<a href='tel:+91{data['phone']}'>+91 {data['phone']}</a>",
            "Shop Name": data['shop_name'],
            "Address": data['address'],
            "City": data['city'],
            "Pincode": data['pincode'],
            "Category": data['shop_category'],
            "ID Proof": data['id_proof'],
            "Shop Documents": data['shop_docs']
        }
    )
    send_html_email("New Shop Owner Application - Trjara", html)

def send_app_user_email(data):
    html = render_email_html(
        "App User Registration",
        f"Hello Aditya, A new app user has registered with the name <strong>{data['name']} on our website trjara.com</strong>.",
        {
            "Name": data['name'],
            "Email": f"<a href='mailto:{data['email']}'>{data['email']}</a>",
            "Phone": f"<a href='tel:+91{data['phone']}'>+91 {data['phone']}</a>",
            "Gender": data['gender']
        }
    )
    send_html_email("New App User Registration - Trjara", html)
