# Chatbot for Academic Advisor Bot
# Simple rule-based chatbot with academic-focused responses

import re
from datetime import datetime

class AcademicChatbot:
    def __init__(self):
        self.responses = {
            # Greetings
            'greeting': [
                "Hello! I'm your Academic Advisor Bot. How can I help you today?",
                "Hi there! I'm here to assist you with your academic queries.",
                "Welcome! I'm your virtual academic assistant. What would you like to know?"
            ],
            
            # Academic queries
            'attendance': [
                "You can check your attendance by logging into your student dashboard. Your attendance percentage is displayed for each subject.",
                "To view attendance, go to Student Dashboard → Attendance section. Contact your faculty if you notice any discrepancies.",
                "Your attendance records are updated regularly. Check the student portal for real-time attendance data."
            ],
            
            'results': [
                "Your results are available in the Student Dashboard under the Results section.",
                "Exam results are published after evaluation. Check your student portal regularly for updates.",
                "For result queries, you can also contact your respective subject faculty or the examination department."
            ],
            
            'assignments': [
                "All assignments are posted in your Student Dashboard. Make sure to check the submission deadlines!",
                "You can find assignment details, descriptions, and due dates in the Assignments section of your portal.",
                "Don't forget to submit assignments before the deadline. Late submissions may not be accepted."
            ],
            
            'timetable': [
                "Your class timetable is available in the Student Dashboard. It shows all your subjects with timings.",
                "Check the Timetable section for your daily class schedule and room numbers.",
                "The timetable is updated regularly. Save it for quick reference!"
            ],
            
            'fees': [
                "You can check your fee status in the Student Dashboard under Fees section.",
                "For fee payment queries, contact the accounts department or check the payment portal.",
                "Make sure to pay fees before the due date to avoid late fees."
            ],
            
            'faculty': [
                "You can find faculty contact details in the Faculty section of the portal.",
                "For subject-specific queries, contact your respective subject faculty during office hours.",
                "Faculty information including office hours and contact details are available in the system."
            ],
            
            # College information
            'college_info': [
                "Cambridge Institute of Technology North Campus offers various undergraduate and postgraduate programs.",
                "Our college focuses on providing quality technical education with excellent infrastructure.",
                "For more information about courses and admissions, visit the college website or contact the admissions office."
            ],
            
            # Technical support
            'login_help': [
                "Having trouble logging in? Make sure you're using the correct username and password.",
                "If you forgot your password, contact the IT department for password reset.",
                "Clear your browser cache and try again if you're facing login issues."
            ],
            
            'technical_support': [
                "For technical issues with the portal, contact the IT support team.",
                "Try refreshing the page or using a different browser if you encounter errors.",
                "Make sure your internet connection is stable for better portal performance."
            ],
            
            # Default responses
            'unknown': [
                "I'm sorry, I didn't understand that. Can you please rephrase your question?",
                "I'm still learning! Could you ask that in a different way?",
                "That's an interesting question! For specific queries, you might want to contact the relevant department."
            ],
            
            'goodbye': [
                "Thank you for using Academic Advisor Bot. Have a great day!",
                "Goodbye! Feel free to ask if you have more questions.",
                "See you later! Good luck with your studies!"
            ]
        }
        
        # Keywords for intent recognition
        self.keywords = {
            'greeting': ['hello', 'hi', 'hey', 'good morning', 'good afternoon', 'good evening'],
            'attendance': ['attendance', 'absent', 'present', 'attendance percentage'],
            'results': ['result', 'marks', 'grade', 'exam', 'score', 'cgpa', 'sgpa'],
            'assignments': ['assignment', 'homework', 'project', 'submission', 'deadline'],
            'timetable': ['timetable', 'schedule', 'class timing', 'class time', 'when is'],
            'fees': ['fees', 'payment', 'fee status', 'amount', 'due date'],
            'faculty': ['faculty', 'teacher', 'professor', 'staff', 'contact'],
            'college_info': ['college', 'campus', 'courses', 'admission', 'about'],
            'login_help': ['login', 'password', 'username', 'sign in', 'access'],
            'technical_support': ['error', 'bug', 'not working', 'problem', 'issue'],
            'goodbye': ['bye', 'goodbye', 'see you', 'thanks', 'thank you']
        }
    
    def get_intent(self, message):
        """Determine the intent of the user message"""
        message_lower = message.lower()
        
        for intent, keywords in self.keywords.items():
            for keyword in keywords:
                if keyword in message_lower:
                    return intent
        
        return 'unknown'
    
    def generate_response(self, message):
        """Generate appropriate response based on user message"""
        intent = self.get_intent(message)
        
        # Get random response from the intent category
        import random
        responses = self.responses.get(intent, self.responses['unknown'])
        response_text = random.choice(responses)
        
        # Determine suggested actions based on intent
        suggested_actions = []
        if intent == 'greeting':
            suggested_actions = ['Check my attendance', 'View my results', 'Show assignments']
        elif intent == 'attendance':
            suggested_actions = ['View detailed attendance', 'Check attendance percentage']
        elif intent == 'results':
            suggested_actions = ['View semester results', 'Check CGPA']
        elif intent == 'assignments':
            suggested_actions = ['View pending assignments', 'Check deadlines']
        elif intent == 'fees':
            suggested_actions = ['View fee details', 'Check payment status']
        elif intent == 'unknown':
            suggested_actions = ['Check attendance', 'View results', 'Show assignments', 'College info']
        
        return {
            'response': response_text,
            'intent': intent,
            'suggested_actions': suggested_actions,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
    
    def get_quick_actions(self):
        """Return quick action buttons for common queries"""
        return [
            'Check my attendance',
            'View my results', 
            'Show my assignments',
            'What is my timetable?',
            'Check fee status',
            'Faculty contact info',
            'Tell me about college',
            'Help with login issues'
        ]

# Initialize chatbot instance
chatbot = AcademicChatbot()