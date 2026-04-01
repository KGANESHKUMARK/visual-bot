import uuid
from typing import Optional, List, Tuple, Dict, Any
from PIL import Image


class SessionMemory:
    """
    Manages session state for image-grounded conversations.
    
    Each session stores:
    - uploaded_image: PIL Image object
    - conversation_history: List of (question, answer) tuples
    - session_id: Unique identifier for the session
    """
    
    def __init__(self):
        self.sessions: Dict[str, Dict[str, Any]] = {}
    
    def create_session(self) -> str:
        """Create a new session and return its ID."""
        session_id = str(uuid.uuid4())
        self.sessions[session_id] = {
            'uploaded_image': None,
            'conversation_history': []
        }
        return session_id
    
    def store_image(self, session_id: str, image: Image.Image) -> None:
        """Store an image in session memory."""
        if session_id in self.sessions:
            self.sessions[session_id]['uploaded_image'] = image
    
    def get_image(self, session_id: str) -> Optional[Image.Image]:
        """Retrieve the stored image from session."""
        if session_id in self.sessions:
            return self.sessions[session_id]['uploaded_image']
        return None
    
    def add_to_history(self, session_id: str, question: str, answer: str) -> None:
        """Add a Q&A pair to conversation history."""
        if session_id in self.sessions:
            self.sessions[session_id]['conversation_history'].append((question, answer))
    
    def get_history(self, session_id: str) -> List[Tuple[str, str]]:
        """Retrieve conversation history."""
        if session_id in self.sessions:
            return self.sessions[session_id]['conversation_history']
        return []
    
    def reset_session(self, session_id: str) -> None:
        """Clear all session data (image + conversation history)."""
        if session_id in self.sessions:
            self.sessions[session_id] = {
                'uploaded_image': None,
                'conversation_history': []
            }
    
    def clear_history(self, session_id: str) -> None:
        """Clear conversation history only (keep image)."""
        if session_id in self.sessions:
            self.sessions[session_id]['conversation_history'] = []
    
    def remove_image(self, session_id: str) -> None:
        """Remove image only (keep conversation history)."""
        if session_id in self.sessions:
            self.sessions[session_id]['uploaded_image'] = None
    
    def get_session_info(self, session_id: str) -> Dict[str, Any]:
        """
        Get session information.
        
        Returns:
            Dictionary with session metadata
        """
        if session_id not in self.sessions:
            return {
                'exists': False,
                'image_loaded': False,
                'turn_count': 0
            }
        
        session = self.sessions[session_id]
        return {
            'exists': True,
            'image_loaded': session['uploaded_image'] is not None,
            'turn_count': len(session['conversation_history'])
        }
