"""Mock WhatsApp service that simulates conversation using generated bot flow."""

from typing import Dict, List, Optional
import json
import logging

logger = logging.getLogger(__name__)


class MockWhatsAppService:
    """Simulates WhatsApp conversation using the generated bot flow."""
    
    def __init__(self, whatsapp_flow: List[Dict], business_info: Dict, quick_replies: Dict):
        """
        Initialize with generated WhatsApp bot data.
        
        Args:
            whatsapp_flow: List of conversation steps
            business_info: Business information
            quick_replies: Quick reply templates
        """
        self.flow = {step['step']: step for step in whatsapp_flow}
        self.business_info = business_info
        self.quick_replies = quick_replies
        self.conversation_state = {}
    
    def start_conversation(self, session_id: str) -> Dict:
        """
        Start a new conversation.
        
        Returns:
            Initial bot message with options
        """
        # Find the greet step
        greet_step = self.flow.get('greet')
        if not greet_step:
            # Fallback to first step
            greet_step = list(self.flow.values())[0]
        
        # Initialize conversation state
        self.conversation_state[session_id] = {
            'current_step': greet_step['step'],
            'history': [],
            'collected_data': {}
        }
        
        return {
            'bot_message': greet_step['message'],
            'options': greet_step.get('options', []),
            'current_step': greet_step['step'],
            'session_id': session_id
        }
    
    def process_message(self, session_id: str, user_message: str, selected_option: Optional[int] = None) -> Dict:
        """
        Process user message and return bot response.
        
        Args:
            session_id: Unique session identifier
            user_message: User's message text
            selected_option: Index of selected option (0-based) if user clicked button
        
        Returns:
            Bot response with next message and options
        """
        # Get conversation state
        state = self.conversation_state.get(session_id)
        if not state:
            return self.start_conversation(session_id)
        
        current_step_name = state['current_step']
        current_step = self.flow.get(current_step_name)
        
        if not current_step:
            return self._error_response(session_id)
        
        # Add user message to history
        state['history'].append({
            'type': 'user',
            'message': user_message
        })
        
        # Determine next step
        next_step_name = self._determine_next_step(
            current_step, 
            user_message, 
            selected_option
        )
        
        # Handle special keywords (quick replies)
        if user_message.lower() in ['pricing', 'price', 'cost']:
            return self._quick_reply_response(session_id, 'pricing')
        elif user_message.lower() in ['location', 'address', 'where']:
            return self._quick_reply_response(session_id, 'location')
        elif user_message.lower() in ['timings', 'timing', 'hours', 'when']:
            return self._quick_reply_response(session_id, 'timings')
        elif user_message.lower() in ['offers', 'offer', 'discount', 'deal']:
            return self._quick_reply_response(session_id, 'offers')
        
        # Get next step
        next_step = self.flow.get(next_step_name)
        if not next_step:
            # Use fallback message
            fallback = current_step.get('fallback_message', "I didn't quite understand that. Could you try again?")
            return {
                'bot_message': fallback,
                'options': current_step.get('options', []),
                'current_step': current_step_name,
                'session_id': session_id
            }
        
        # Update state
        state['current_step'] = next_step_name
        state['history'].append({
            'type': 'bot',
            'message': next_step['message']
        })
        
        # Collect data if specified
        if 'data_to_collect' in next_step:
            for field in next_step['data_to_collect']:
                state['collected_data'][field] = user_message
        
        # Personalize message with collected data
        bot_message = self._personalize_message(next_step['message'], state['collected_data'])
        
        return {
            'bot_message': bot_message,
            'options': next_step.get('options', []),
            'current_step': next_step_name,
            'session_id': session_id,
            'collected_data': state['collected_data']
        }
    
    def _determine_next_step(self, current_step: Dict, user_message: str, selected_option: Optional[int]) -> str:
        """Determine next step based on user input."""
        next_step_mapping = current_step.get('next_step_mapping', {})
        
        # If user selected an option button
        if selected_option is not None and selected_option < len(current_step.get('options', [])):
            option_key = f'option_{selected_option + 1}'
            return next_step_mapping.get(option_key, current_step['step'])
        
        # Try to match user message with options
        options = current_step.get('options', [])
        user_lower = user_message.lower().strip()
        
        for idx, option in enumerate(options):
            option_lower = option.lower().strip()
            # Remove emojis for comparison
            option_text = ''.join(char for char in option_lower if char.isalnum() or char.isspace())
            user_text = ''.join(char for char in user_lower if char.isalnum() or char.isspace())
            
            if option_text in user_text or user_text in option_text:
                option_key = f'option_{idx + 1}'
                return next_step_mapping.get(option_key, current_step['step'])
        
        # Check for common affirmative/negative responses
        if user_lower in ['yes', 'yeah', 'yep', 'sure', 'ok', 'okay', 'y']:
            return next_step_mapping.get('option_1', current_step['step'])
        elif user_lower in ['no', 'nope', 'nah', 'n']:
            return next_step_mapping.get('option_2', current_step['step'])
        
        # Default to first option or stay on current step
        return next_step_mapping.get('option_1', current_step['step'])
    
    def _personalize_message(self, message: str, collected_data: Dict) -> str:
        """Replace placeholders in message with collected data."""
        personalized = message
        
        # Replace common placeholders
        if 'name' in collected_data:
            personalized = personalized.replace('[Name]', collected_data['name'])
            personalized = personalized.replace('[name]', collected_data['name'])
        
        if 'phone' in collected_data:
            personalized = personalized.replace('[phone]', collected_data['phone'])
        
        if 'email' in collected_data:
            personalized = personalized.replace('[email]', collected_data['email'])
        
        # Add business info
        personalized = personalized.replace('[Business Name]', self.business_info.get('name', 'Our Business'))
        personalized = personalized.replace('[Location]', self.business_info.get('location', 'our location'))
        
        return personalized
    
    def _quick_reply_response(self, session_id: str, reply_type: str) -> Dict:
        """Return quick reply response."""
        state = self.conversation_state.get(session_id, {})
        current_step = state.get('current_step', 'greet')
        
        message = self.quick_replies.get(reply_type, "I don't have that information right now.")
        
        return {
            'bot_message': message,
            'options': ['👍 Thanks!', '❓ Ask something else', '📞 Talk to human'],
            'current_step': current_step,
            'session_id': session_id,
            'is_quick_reply': True
        }
    
    def _error_response(self, session_id: str) -> Dict:
        """Return error response."""
        return {
            'bot_message': "Oops! Something went wrong. Let's start over. 😊",
            'options': ['🔄 Restart conversation'],
            'current_step': 'error',
            'session_id': session_id
        }
    
    def get_conversation_history(self, session_id: str) -> List[Dict]:
        """Get full conversation history."""
        state = self.conversation_state.get(session_id, {})
        return state.get('history', [])
    
    def reset_conversation(self, session_id: str):
        """Reset conversation for a session."""
        if session_id in self.conversation_state:
            del self.conversation_state[session_id]
