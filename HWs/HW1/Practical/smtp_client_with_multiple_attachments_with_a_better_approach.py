import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import os


def send_email_with_attachments(sender, recipient, subject, body, attachment_paths=None):
    try:
        message = MIMEMultipart()
        message['From'] = sender
        message['To'] = recipient
        message['Subject'] = subject

        message.attach(MIMEText(body, 'plain'))

        if attachment_paths:
            for path in attachment_paths:
                if os.path.exists(path):
                    part = MIMEBase('application', 'octet-stream')
                    with open(path, 'rb') as file:
                        part.set_payload(file.read())
                    encoders.encode_base64(part)
                    part.add_header('Content-Disposition', f'attachment; filename={os.path.basename(path)}')
                    message.attach(part)
                else:
                    print(f"Attachment file not found: {path}")

        smtp_server = 'localhost'
        smtp_port = 25
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.send_message(message)
            print('Email sent successfully.')

    except Exception as e:
        print(f"An error occurred: {e}")


def main():
    sender = 'sender@example.com'
    recipient = 'recipient@example.com'
    subject = 'Test Email with Multiple Attachments'
    body = 'Hello, this is a test email with multiple attachments sent from the SMTP client.'
    attachment_paths = ['testfile1.txt', 'testfile2.jpg']
    send_email_with_attachments(sender, recipient, subject, body, attachment_paths)


if __name__ == "__main__":
    main()
