# Simple HTTPS Server with mTLS (No Directory Listing)

This is a Python-based HTTPS server that supports **mutual TLS (mTLS)** authentication and the ability to serve files from a specified directory.  

Unlike the default Python HTTP server, this implementation:
- **Disables directory listings** for security.  
- Allows serving a custom directory using the `-d` flag.  
- Supports **optional mutual TLS** client authentication.  

---

## 🔧 Requirements
- Python 3.7+
- An SSL/TLS certificate and private key
- (Optional) A CA certificate if enabling mTLS

---

## 🚀 Usage

### Generate Self-Signed Certificate (for testing)
```bash
openssl req -x509 -newkey rsa:4096 -keyout server.key -out server.crt -days 365 -nodes
```
### Run the Server
```bash
python3 SimpleHTTPSServer.py -p <port> -c <server.crt> -k <server.key> -m [optional] -d </path/to/dir>
```
