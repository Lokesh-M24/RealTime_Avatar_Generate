import socketio
import json
import time
from typing import Dict, Optional

class UnitySocketClient:
    def __init__(self, host='localhost', port=5000):
        self.sio = socketio.Client()
        self.host = host
        self.port = port
        self.connected = False
        
        # Setup event handlers
        self.setup_events()
    
    def setup_events(self):
        @self.sio.event
        def connect():
            print("Connected to Unity!")
            self.connected = True
        
        @self.sio.event
        def disconnect():
            print("Disconnected from Unity!")
            self.connected = False
        
        @self.sio.event
        def connect_error(data):
            print(f"Connection failed: {data}")
    
    def connect_to_unity(self):
        """Connect to Unity socket server"""
        try:
            self.sio.connect(f'http://{self.host}:{self.port}')
            return True
        except Exception as e:
            print(f"Failed to connect to Unity: {e}")
            return False
    
    def send_attributes(self, attributes: Dict):
        """Send face attributes to Unity"""
        if not self.connected:
            return False
        
        try:
            self.sio.emit('face_attributes', attributes)
            print(f"Sent to Unity: {attributes}")
            return True
        except Exception as e:
            print(f"Failed to send data: {e}")
            return False
    
    def disconnect(self):
        """Disconnect from Unity"""
        if self.connected:
            self.sio.disconnect()

class LocalAPIServer:
    """Alternative communication method using local file"""
    def __init__(self, file_path='attributes.json'):
        self.file_path = file_path
    
    def send_attributes(self, attributes: Dict):
        """Write attributes to local JSON file"""
        try:
            with open(self.file_path, 'w') as f:
                json.dump(attributes, f, indent=2)
            return True
        except Exception as e:
            print(f"Failed to write attributes file: {e}")
            return False