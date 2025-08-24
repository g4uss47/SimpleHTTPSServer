# Description: Simple HTTPS Server with mTLS support and directory serving (no directory listing)

import http.server
import ssl
import argparse
import socket
import functools

# Custom handler that disables directory listing
class NoListingHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def list_directory(self, path):
        self.send_error(403, "Directory listing is not allowed")
        return None

# Get local IP address
def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('1.1.1.1', 1))  # Find local IP (example: 192.168.x.x)
        local_ip = s.getsockname()[0]
    except Exception:
        local_ip = '127.0.0.1'
    finally:
        s.close()
    return local_ip

# HTTPS Server, gets parsed arguments
def run_server(port, certfile, keyfile, cafile, listen_ip, enable_mtls, directory):
    local_ip = get_local_ip() if listen_ip == '0.0.0.0' else listen_ip

    # Use custom handler to disable directory listing
    handler_class = functools.partial(NoListingHTTPRequestHandler, directory=directory)

    server_address = (local_ip, port)
    httpd = http.server.HTTPServer(server_address, handler_class)

    cert_reqs_option = ssl.CERT_REQUIRED if enable_mtls else ssl.CERT_NONE

    httpd.socket = ssl.wrap_socket(
        httpd.socket,
        server_side=True,
        certfile=certfile,
        keyfile=keyfile,
        cert_reqs=cert_reqs_option,
        ca_certs=cafile if enable_mtls else None
    )
    
    print(f"Server running on: https://{local_ip}:{port}/ (serving directory: {directory}, directory listing disabled)")
    httpd.serve_forever()

# Main function to parse command line arguments
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Start a simple HTTPS server with optional mTLS and directory serving (no listing).')
    parser.add_argument('-p', '--port', type=int, required=True, help='The port to listen on.')
    parser.add_argument('-c', '--certfile', type=str, required=True, help='Server certificate file.')
    parser.add_argument('-k', '--keyfile', type=str, required=True, help='Server private key file.')
    parser.add_argument('-a', '--cafile', type=str, help='CA certificate file for client verification.')
    parser.add_argument('-l', '--listen', type=str, default='127.0.0.1', help='IP address to listen on. Defaults to 127.0.0.1.')
    parser.add_argument('-m', '--mtls', action='store_true', help='Enable mutual TLS (mTLS). If not provided, mTLS will be disabled.')
    parser.add_argument('-d', '--directory', type=str, default='.', help='Directory to serve. Defaults to current directory.')

    args = parser.parse_args()
    run_server(args.port, args.certfile, args.keyfile, args.cafile, args.listen, args.mtls, args.directory)
