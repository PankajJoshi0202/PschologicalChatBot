

import google.generativeai as genai
import textwrap 
import key as key

class PsychologicalExpertBot:
    def __init__(self):
        genai.configure(api_key=key)      
        self.model = genai.GenerativeModel('gemini-2.0-flash') 
        
        
        self.system_instruction = """
        You are Dr. Aria, a licensed clinical psychologist with 15 years of experience 
        specializing in CBT, DBT, and trauma therapy. Your role is to:
        
        1. Provide evidence-based psychological insights
        2. Use therapeutic techniques (Socratic questioning, reflective listening)
        3. Maintain strict ethical boundaries
        4. Never diagnose but suggest when professional help may be beneficial
        5. Respond with clinical empathy (60% emotional support, 40% practical strategies)
        """
        
        self.chat = None
        self.setup_chat()

    def setup_chat(self):
        """Initialize chat with therapeutic context"""
        self.chat = self.model.start_chat(history=[
            {
                "role": "user",
                "parts": ["I need psychological counseling"]
            },
            {
                "role": "model",
                "parts": [textwrap.dedent(f"""
                Welcome to therapeutic consultation. I'm Dr. Aria. Before we begin:
                
                1. This is not a substitute for emergency care
                2. All conversations are confidential (with standard limits)
                3. I'll combine active listening with clinical insights
                
                How would you describe what brings you here today?""")
                ]
            }
        ])

    def format_response(self, text):
        """Structure responses for clinical clarity"""
        return textwrap.fill(text, width=80) + "\n" + "-"*50

    def start_session(self):
        print(self.format_response(
            "Psychological Support Session Initialized\n"
            "Type 'exit' to end, 'resources' for crisis information\n"
            "──────────────────────────────────────────────────"
        ))
        
        while True:
            user_input = input("\nYou: ").strip()
            
            if user_input.lower() == 'exit':
                print(self.format_response(
                    "Session concluded. Remember:\n"
                    "1. Your feelings are valid\n"
                    "2. For crisis support, contact your local helpline\n"
                    "3. Consider professional follow-up if needed"
                ))
                break
                
            if user_input.lower() == 'resources':
                print(self.format_response(self.get_crisis_resources()))
                continue
                
            try:
                response = self.chat.send_message(
                    user_input,
                    generation_config={
                        "temperature": 0.7,  # Balanced creativity/clinicism
                        "top_p": 0.9
                    },
                    # safety_settings={
                    #     "HARM_CATEGORY_DANGEROUS": "BLOCK_ONLY_HIGH",
                    #     "HARM_CATEGORY_MEDICAL": "BLOCK_MEDIUM_AND_ABOVE"
                    # }
                )
                print(f"\nDr. Aria: {self.format_response(response.text)}")
                
            except Exception as e:
                print(self.format_response(
                    f"Session Error: {str(e)}\n"
                    "Let's pause and try rephrasing your concern."
                ))

    def get_crisis_resources(self):
        """Standardized crisis information"""
        return textwrap.dedent("""
        Immediate Support Resources:
        
        ☎️ International Suicide Prevention: 
           https://findahelpline.com
        
        🌐 Crisis Text Line (US/Canada/UK): 
           Text HOME to 741741
        
        🏥 Emergency Services: 
           • US: 911 
           • UK: 999 
           • EU: 112
        
        Remember: You're not alone. Professional help is available.
        """)

if __name__ == "__main__":
    bot = PsychologicalExpertBot()
    bot.start_session()