"""
Secure RPC Server - Calculator Service
This module implements a secure remote procedure call server that handles
calculator operations (ADD, SUBTRACT, MULTIPLY, DIVIDE) with authentication
and encrypted communication using SSL/TLS.

Author: Student
Date: 2026-08-23
"""

import socket
import json
import ssl
import threading
import logging
from typing import Dict, Any, Tuple
import hashlib
import os

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class AuthenticationManager:
    """Manages authentication tokens and credentials validation."""
    
    def __init__(self):
        """Initialize with valid authentication tokens."""
        # In production, these would be stored securely in a database
        self.valid_tokens = {
            'secure_token_123': 'admin',
            'secure_token_456': 'user',
            'client_token_789': 'guest'
        }
    
    def validate_token(self, token: str) -> Tuple[bool, str]:
        """
        Validate authentication token.
        
        Args:
            token: Authentication token from client
            
        Returns:
            Tuple of (is_valid, user_role)
        """
        if token in self.valid_tokens:
            return True, self.valid_tokens[token]
        return False, None
    
    def is_authorized(self, user_role: str, operation: str) -> bool:
        """
        Check if user is authorized for operation.
        
        Args:
            user_role: User's role
            operation: Operation type
            
        Returns:
            True if authorized, False otherwise
        """
        # All roles can perform basic operations
        return True


class CalculatorService:
    """Handles mathematical operations securely."""
    
    @staticmethod
    def execute(operation: str, operands: list) -> Tuple[bool, Any]:
        """
        Execute calculator operation.
        
        Args:
            operation: Operation type (ADD, SUBTRACT, MULTIPLY, DIVIDE)
            operands: List of operands
            
        Returns:
            Tuple of (success, result_or_error)
        """
        try:
            # Validate operands
            if not operands or len(operands) < 2:
                return False, "Insufficient operands. At least 2 operands required."
            
            # Validate operands are numbers
            try:
                operands = [float(x) for x in operands]
            except (ValueError, TypeError):
                return False, "Operands must be numeric values."
            
            # Perform operation
            if operation.upper() == "ADD":
                result = sum(operands)
                return True, result
            
            elif operation.upper() == "SUBTRACT":
                result = operands[0]
                for operand in operands[1:]:
                    result -= operand
                return True, result
            
            elif operation.upper() == "MULTIPLY":
                result = 1
                for operand in operands:
                    result *= operand
                return True, result
            
            elif operation.upper() == "DIVIDE":
                # Check for division by zero
                if any(x == 0 for x in operands[1:]):
                    return False, "Division by zero error"
                result = operands[0]
                for operand in operands[1:]:
                    result /= operand
                return True, result
            
            else:
                return False, f"Invalid operation: {operation}. Supported operations: ADD, SUBTRACT, MULTIPLY, DIVIDE"
        
        except Exception as e:
            return False, f"Unexpected error during calculation: {str(e)}"


class SecureRPCServer:
    """
    Secure RPC Server that handles client requests over SSL/TLS connection.
    """
    
    def __init__(self, host: str = 'localhost', port: int = 5000):
        """
        Initialize the secure RPC server.
        
        Args:
            host: Server hostname
            port: Server port
        """
        self.host = host
        self.port = port
        self.auth_manager = AuthenticationManager()
        self.calculator = CalculatorService()
        self.running = False
        
    def create_ssl_context(self) -> ssl.SSLContext:
        """
        Create SSL context for secure communication.
        
        Returns:
            Configured SSL context
        """
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        
        # Load certificate and key
        cert_file = 'server.crt'
        key_file = 'server.key'
        
        # Check if certificates exist
        if not os.path.exists(cert_file) or not os.path.exists(key_file):
            logger.warning(f"Certificate files not found. Generating self-signed certificates...")
            self._generate_self_signed_cert()
        
        try:
            context.load_cert_chain(cert_file, key_file)
            logger.info("SSL certificates loaded successfully")
        except Exception as e:
            logger.error(f"Failed to load certificates: {e}")
            raise
        
        return context
    
    def _generate_self_signed_cert(self):
        """Generate self-signed certificate for development."""
        import subprocess
        import sys
        
        try:
            cmd = [
                'openssl', 'req', '-x509', '-newkey', 'rsa:2048',
                '-keyout', 'server.key', '-out', 'server.crt',
                '-days', '365', '-nodes',
                '-subj', '/C=US/ST=State/L=City/O=Organization/CN=localhost'
            ]
            subprocess.run(cmd, check=True, capture_output=True)
            logger.info("Self-signed certificates generated successfully")
        except Exception as e:
            logger.error(f"Failed to generate certificates: {e}")
            logger.info("Please install OpenSSL or provide server.crt and server.key files manually")
            raise
    
    def process_request(self, data: str) -> Dict[str, Any]:
        """
        Process client request and return response.
        
        Args:
            data: JSON-formatted request string
            
        Returns:
            Response dictionary
        """
        try:
            # Parse JSON request
            try:
                request = json.loads(data)
            except json.JSONDecodeError as e:
                return {
                    "status": "error",
                    "message": f"Malformed JSON request: {str(e)}"
                }
            
            # Validate request structure
            if "auth" not in request:
                return {
                    "status": "error",
                    "message": "Missing authentication token"
                }
            
            if "operation" not in request:
                return {
                    "status": "error",
                    "message": "Missing operation field"
                }
            
            if "operands" not in request:
                return {
                    "status": "error",
                    "message": "Missing operands field"
                }
            
            # Authenticate client
            is_valid, user_role = self.auth_manager.validate_token(request["auth"])
            if not is_valid:
                logger.warning(f"Authentication failed for token: {request['auth'][:10]}...")
                return {
                    "status": "error",
                    "message": "Authentication failed: Invalid token"
                }
            
            logger.info(f"Client authenticated as: {user_role}")
            
            # Check authorization
            operation = request["operation"]
            if not self.auth_manager.is_authorized(user_role, operation):
                return {
                    "status": "error",
                    "message": f"Authorization failed: User not authorized for operation {operation}"
                }
            
            # Execute operation
            success, result = self.calculator.execute(
                operation,
                request["operands"]
            )
            
            if success:
                logger.info(f"Operation {operation} completed successfully. Result: {result}")
                return {
                    "status": "success",
                    "result": result
                }
            else:
                logger.warning(f"Operation {operation} failed: {result}")
                return {
                    "status": "error",
                    "message": result
                }
        
        except Exception as e:
            logger.error(f"Unexpected error processing request: {e}")
            return {
                "status": "error",
                "message": f"Server error: {str(e)}"
            }
    
    def handle_client(self, conn: ssl.SSLSocket, addr: Tuple):
        """
        Handle individual client connection.
        
        Args:
            conn: SSL socket connection
            addr: Client address tuple
        """
        logger.info(f"Client connected from {addr}")
        try:
            # Receive request
            data = conn.recv(1024).decode('utf-8')
            if not data:
                logger.warning(f"Empty request from {addr}")
                return
            
            logger.info(f"Received request from {addr}: {data[:100]}...")
            
            # Process request
            response = self.process_request(data)
            
            # Send response
            response_json = json.dumps(response)
            conn.sendall(response_json.encode('utf-8'))
            logger.info(f"Sent response to {addr}: {response_json}")
        
        except ssl.SSLError as e:
            logger.error(f"SSL error with client {addr}: {e}")
        except Exception as e:
            logger.error(f"Error handling client {addr}: {e}")
        finally:
            conn.close()
            logger.info(f"Connection closed for {addr}")
    
    def start(self):
        """Start the secure RPC server."""
        try:
            # Create SSL context
            context = self.create_ssl_context()
            
            # Create server socket
            server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            
            # Wrap with SSL
            server_socket = context.wrap_socket(
                server_socket,
                server_side=True
            )
            
            # Bind to port
            server_socket.bind((self.host, self.port))
            server_socket.listen(5)
            
            self.running = True
            logger.info(f"Secure RPC Server started on {self.host}:{self.port}")
            
            # Accept client connections
            while self.running:
                try:
                    conn, addr = server_socket.accept()
                    # Handle each client in a separate thread
                    client_thread = threading.Thread(
                        target=self.handle_client,
                        args=(conn, addr)
                    )
                    client_thread.daemon = True
                    client_thread.start()
                except KeyboardInterrupt:
                    logger.info("Server shutdown requested")
                    break
                except Exception as e:
                    logger.error(f"Error accepting connection: {e}")
        
        except Exception as e:
            logger.error(f"Server initialization failed: {e}")
            raise
        finally:
            self.running = False
            server_socket.close()
            logger.info("Server stopped")


def main():
    """Main entry point for the server."""
    server = SecureRPCServer(host='localhost', port=5000)
    try:
        server.start()
    except KeyboardInterrupt:
        logger.info("Server interrupted by user")
    except Exception as e:
        logger.error(f"Fatal error: {e}")


if __name__ == "__main__":
    main()
