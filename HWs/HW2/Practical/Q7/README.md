# DNS Data Transfer

This project implements a reliable protocol to transfer data over DNS packets. It includes a client-server architecture where the client sends a message encoded into DNS TXT record queries, and the server reassembles and decodes the message.

## Table of Contents
1. [Overview](#overview)
2. [Features](#features)
3. [Setup](#setup)
4. [Usage](#usage)
5. [Code Structure](#code-structure)
6. [Protocol Description](#protocol-description)
7. [Testing](#testing)
8. [Limitations](#limitations)

---

## Overview

The goal of this project is to demonstrate data transfer over DNS queries in a reliable manner, despite the inherently unreliable nature of UDP. The protocol ensures:
- Reliable message delivery
- Ordered assembly of message chunks
- Handling of packet loss and retransmissions

---

## Features

- **Base64 Encoding**: Messages are encoded into Base64 to ensure compatibility with DNS name fields.
- **Chunked Transmission**: Long messages are split into manageable chunks.
- **Error Handling**: Retransmission logic handles packet loss and ensures all chunks are received.
- **Protocol Reliability**: The server reassembles and verifies the full message.

---

## Setup

1. **Install Dependencies**:
   - Python 3.8 or later
   - Required Python libraries (listed in `requirements.txt`)

   ```bash
   make setup
   ```

2. **Build the Project**:
   ```bash
   make build
   ```

---

## Usage

1. **Start the DNS Server**:
   ```bash
   make run-server
   ```

2. **Run the Client**:
   ```bash
   make run-client
   ```

3. To test the protocol end-to-end:
   ```bash
   make test
   ```

---

## Code Structure

- `client.py`: Implements the client-side logic to encode, split, and send the message using DNS queries.
- `server.py`: Implements the server-side logic to receive, reassemble, and decode the message.
- `Makefile`: Simplifies project setup, building, and execution.
- `requirements.txt`: Lists required Python libraries.

---

## Protocol Description

1. **Message Encoding**:
   - The client encodes the input message using Base64.
   - The encoded message is split into 50-character chunks to fit within DNS name field limits.

2. **DNS Query Structure**:
   - Each chunk is appended to a DNS query in the format:
     ```
     <chunk>.<index>.<total_chunks>.example.com
     ```

3. **Client Logic**:
   - Sends DNS queries with the encoded chunks to the server.
   - Retries sending a chunk up to 3 times if no acknowledgment is received.

4. **Server Logic**:
   - Listens for incoming DNS queries on port 53.
   - Extracts chunk data, index, and total number of chunks from the query.
   - Reassembles the complete message once all chunks are received and decodes it back to the original message.

5. **Error Handling**:
   - The client resends any unacknowledged chunk after a timeout.
   - The server sends acknowledgments for received chunks to ensure reliability.

---

## Testing

1. Run the server in one terminal window:
   ```bash
   make run-server
   ```

2. Run the client in another terminal window:
   ```bash
   make run-client
   ```

3. Verify:
   - The server outputs the received chunks and reconstructs the full message.
   - Wireshark or similar tools can confirm that all packets are valid DNS queries.

---

## Limitations

1. **Packet Size**: The protocol is designed for small-to-medium-sized messages due to DNS packet size limits.
2. **DNS Query Overhead**: The use of Base64 encoding and chunk metadata increases the query size.
3. **Performance**: Retransmissions due to UDP's unreliability may cause delays.

---

## Example

### Client Output:
```
Chunk 0 acknowledged by server
Chunk 1 acknowledged by server
Message sent successfully!
```

### Server Output:
```
Received chunk 0: SGVsbG8sIFJlbGlhYmxlIEROUyBvdmVyIFVEUCE=
Received chunk 1: IQ==
Complete message received: Hello, Reliable DNS over UDP!
```

---

This project demonstrates how DNS can be utilized creatively for data transfer while ensuring reliability. For any questions or issues, feel free to contact the developer.
