import socket
import base64
import os


def send_email_with_attachments(sender, recipient, subject, body, attachment_paths=None):
    try:
        smtp_server = 'localhost'
        smtp_port = 25
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect((smtp_server, smtp_port))
        print(f"Connected to SMTP server at {smtp_server}:{smtp_port}")

        recv = client_socket.recv(1024).decode()
        if not recv.startswith('220'):
            print('220 reply not received from server.')
            client_socket.close()
            return

        helo_command = 'HELO localhost\r\n'
        client_socket.send(helo_command.encode())
        recv = client_socket.recv(1024).decode()
        if not recv.startswith('250'):
            print('250 reply not received from server after HELO.')
            client_socket.close()
            return

        mail_from_command = f'MAIL FROM:<{sender}>\r\n'
        client_socket.send(mail_from_command.encode())
        recv = client_socket.recv(1024).decode()
        if not recv.startswith('250'):
            print('250 reply not received from server after MAIL FROM.')
            client_socket.close()
            return

        rcpt_to_command = f'RCPT TO:<{recipient}>\r\n'
        client_socket.send(rcpt_to_command.encode())
        recv = client_socket.recv(1024).decode()
        if not recv.startswith('250'):
            print('250 reply not received from server after RCPT TO.')
            client_socket.close()
            return

        data_command = 'DATA\r\n'
        client_socket.send(data_command.encode())
        recv = client_socket.recv(1024).decode()
        if not recv.startswith('354'):
            print('354 reply not received from server after DATA.')
            client_socket.close()
            return

        boundary = "----=_Boundary_123456"
        headers = (
            f"From: {sender}\r\n"
            f"To: {recipient}\r\n"
            f"Subject: {subject}\r\n"
            f"Content-Type: multipart/mixed; boundary=\"{boundary}\"\r\n\r\n"
        )

        message_body = (
            f"--{boundary}\r\n"
            "Content-Type: text/plain; charset=\"utf-8\"\r\n"
            "Content-Transfer-Encoding: 7bit\r\n\r\n"
            f"{body}\r\n"
        )

        attachment_body = ""
        if attachment_paths:
            for path in attachment_paths:
                if os.path.exists(path):
                    filename = os.path.basename(path)
                    with open(path, "rb") as file:
                        encoded_file = base64.b64encode(file.read()).decode()
                    attachment_body += (
                        f"--{boundary}\r\n"
                        f"Content-Type: application/octet-stream; name=\"{filename}\"\r\n"
                        f"Content-Transfer-Encoding: base64\r\n"
                        f"Content-Disposition: attachment; filename=\"{filename}\"\r\n\r\n"
                        f"{encoded_file}\r\n"
                    )

        end_email = f"--{boundary}--\r\n.\r\n"

        email_content = headers + message_body + attachment_body + end_email
        client_socket.send(email_content.encode())

        recv = client_socket.recv(1024).decode()
        if not recv.startswith('250'):
            print('250 reply not received from server after sending email content.')
            client_socket.close()
            return

        quit_command = 'QUIT\r\n'
        client_socket.send(quit_command.encode())
        recv = client_socket.recv(1024).decode()
        if not recv.startswith('221'):
            print('221 reply not received from server after QUIT.')
            client_socket.close()
            return

        client_socket.close()
        print('Email sent successfully.')

    except Exception as e:
        print(f'An error occurred: {e}')


def main():
    sender = 'sender@example.com'
    recipient = 'recipient@example.com'
    subject = 'Test Email with Multiple Attachments'
    body = 'Hello, this is a test email with multiple attachments sent from the SMTP client.'
    attachment_paths = ['testfile1.txt', 'testfile2.pdf']
    send_email_with_attachments(sender, recipient, subject, body, attachment_paths)


if __name__ == "__main__":
    main()
