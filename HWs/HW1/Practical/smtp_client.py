import socket


def send_email(sender, recipient, subject, body):
    try:
        smtp_server = 'localhost'
        smtp_port = 25
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect((smtp_server, smtp_port))
        print(f"Connected to SMTP server at {smtp_server}:{smtp_port}")

        recv = client_socket.recv(1024).decode()
        print(f"Server: {recv}")
        if not recv.startswith('220'):
            print('220 reply not received from server.')
            client_socket.close()
            return

        helo_command = 'HELO localhost\r\n'
        client_socket.send(helo_command.encode())
        recv = client_socket.recv(1024).decode()
        print(f"Server: {recv}")
        if not recv.startswith('250'):
            print('250 reply not received from server after HELO.')
            client_socket.close()
            return

        mail_from_command = f'MAIL FROM:<{sender}>\r\n'
        client_socket.send(mail_from_command.encode())
        recv = client_socket.recv(1024).decode()
        print(f"Server: {recv}")
        if not recv.startswith('250'):
            print('250 reply not received from server after MAIL FROM.')
            client_socket.close()
            return

        rcpt_to_command = f'RCPT TO:<{recipient}>\r\n'
        client_socket.send(rcpt_to_command.encode())
        recv = client_socket.recv(1024).decode()
        print(f"Server: {recv}")
        if not recv.startswith('250'):
            print('250 reply not received from server after RCPT TO.')
            client_socket.close()
            return

        data_command = 'DATA\r\n'
        client_socket.send(data_command.encode())
        recv = client_socket.recv(1024).decode()
        print(f"Server: {recv}")
        if not recv.startswith('354'):
            print('354 reply not received from server after DATA.')
            client_socket.close()
            return

        email_headers = f"From: {sender}\r\nTo: {recipient}\r\nSubject: {subject}\r\n\r\n"
        email_content = email_headers + body + "\r\n.\r\n"
        client_socket.send(email_content.encode())
        recv = client_socket.recv(1024).decode()
        print(f"Server: {recv}")
        if not recv.startswith('250'):
            print('250 reply not received from server after sending email content.')
            client_socket.close()
            return

        quit_command = 'QUIT\r\n'
        client_socket.send(quit_command.encode())
        recv = client_socket.recv(1024).decode()
        print(f"Server: {recv}")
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
    subject = 'Test Email'
    body = 'Hello, this is a test email sent from the SMTP client.'
    send_email(sender, recipient, subject, body)


if __name__ == "__main__":
    main()
