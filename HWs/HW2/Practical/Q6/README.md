# DNS Resolver Project

## Author Information
- **Name:** Mehran Bakhtiari  
- **Student ID:** 400104801

## Project Overview
This project implements a lightweight DNS resolver server that listens for DNS A-type queries on port `5353`. The server responds to queries by looking up domain-to-IP mappings in a local hosts file located at `/etc/myhosts`. It processes DNS packets according to the DNS protocol specification described in [RFC 1035](https://datatracker.ietf.org/doc/html/rfc1035). The server is capable of handling multiple queries concurrently using threading.

## Features
1. Listens on UDP port `5353` for incoming DNS queries.
2. Supports A-type DNS queries to resolve domain names to IPv4 addresses.
3. Uses a custom hosts file (`/etc/myhosts`) for domain-to-IP mappings.
4. Implements basic DNS packet parsing and response generation.
5. Handles concurrent queries using multithreading.
6. Returns an appropriate error response for unsupported queries or unknown domains.

## File Structure
- `dns_server.py`: The main script implementing the DNS resolver.
- `/etc/myhosts`: Custom hosts file for domain-to-IP mappings. The format is:
  ```
  <IP Address> <Domain>
  ```
  Example:
  ```
  192.168.1.1 example.com
  8.8.8.8 google.com
  ```

## How It Works
1. **Load Mappings:** The server reads the `/etc/myhosts` file to load domain-to-IP mappings into memory.
2. **Packet Parsing:** Incoming DNS queries are parsed to extract the domain name and query type.
3. **Response Generation:** If the query type is A (IPv4) and the domain exists in the mappings:
   - A response packet is generated with the corresponding IP address.
   - Otherwise, an error response is returned.
4. **Concurrency:** Each incoming query is processed in a separate thread to ensure parallel handling of requests.

## Usage Instructions

### Prerequisites
- Python 3.x installed on your system.
- A properly formatted `/etc/myhosts` file with domain-to-IP mappings.

### Running the Server
1. Ensure the `/etc/myhosts` file exists and is correctly formatted.
2. Start the server:
   ```bash
   python3 dns_server.py
   ```
3. The server will listen for incoming DNS queries on port `5353`.

### Testing the Server
You can use `dig` or `nslookup` to test the server. For example:
```bash
dig @127.0.0.1 -p 5353 example.com
```

### Stopping the Server
Use `Ctrl+C` to stop the server.

## Code Explanation

### Key Functions
1. **`load_mappings()`**:
   - Reads the `/etc/myhosts` file and loads domain-to-IP mappings into a dictionary.
   - Ignores blank lines and comments.

2. **`parse_query(data)`**:
   - Parses incoming DNS queries to extract the domain name and query type.
   - Traverses the DNS packet's question section to retrieve the domain name.

3. **`build_response(query, domain_name, ip_address)`**:
   - Constructs a DNS response packet.
   - Includes the queried domain name, query type, and the corresponding IP address.

4. **`handle_client(data, addr, mappings, server_socket)`**:
   - Processes individual DNS queries.
   - Checks if the domain exists in the mappings and sends an appropriate response.
   - Creates error responses for unsupported query types or unknown domains.

5. **`start_server()`**:
   - Initializes the server socket and starts listening for incoming DNS queries.
   - Spawns a new thread for each query to handle it concurrently.

### Protocol Implementation
The server implements core DNS functionality based on [RFC 1035](https://datatracker.ietf.org/doc/html/rfc1035):
- Extracts and constructs DNS packets manually without using external libraries.
- Supports only A-type queries and IPv4 addresses.

### Error Handling
- If the `/etc/myhosts` file is not found, the server exits with an error message.
- Unsupported query types or unknown domains return an appropriate DNS error code.

## Limitations
1. Only supports A-type (IPv4) queries.
2. Does not support recursive DNS resolution.
3. Requires the `/etc/myhosts` file to be manually maintained.

## Future Improvements
1. Add support for additional query types (e.g., AAAA, MX).
2. Implement caching for improved performance.
3. Support recursive resolution for domains not found in the local hosts file.

## License
This project is for educational purposes and adheres to the academic integrity policies of the respective institution.
