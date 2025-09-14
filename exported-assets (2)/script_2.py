# Create enhanced mobile app simulator with roadmap and voice features
enhanced_mobile_app = '''
# enhanced_mobile_app_with_roadmap.py - Mobile app with roadmap and voice features
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import requests
import json
import base64
from PIL import Image, ImageTk
import io
import threading
import pyttsx3
import speech_recognition as sr

class EnhancedMobileAppSimulator:
    """Enhanced mobile app simulator with roadmap and voice capabilities"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🌾 Enhanced Agricultural Assistant - Mobile App")
        self.root.geometry("450x800")
        self.root.configure(bg='#f0f8f0')
        
        self.api_base = "http://localhost:5000/api"
        self.current_image = None
        self.current_language = "english"
        
        # Voice components
        self.tts_engine = None
        self.speech_recognizer = None
        self.microphone = None
        self.setup_voice_components()
        
        self.setup_ui()
        
    def setup_voice_components(self):
        """Setup voice recognition and text-to-speech"""
        try:
            # Initialize text-to-speech
            self.tts_engine = pyttsx3.init()
            voices = self.tts_engine.getProperty('voices')
            if voices:
                self.tts_engine.setProperty('voice', voices[0].id)
            self.tts_engine.setProperty('rate', 180)
            self.tts_engine.setProperty('volume', 0.8)
            
            # Initialize speech recognition
            self.speech_recognizer = sr.Recognizer()
            self.microphone = sr.Microphone()
            
            # Adjust for ambient noise
            with self.microphone as source:
                self.speech_recognizer.adjust_for_ambient_noise(source, duration=0.5)
                
        except Exception as e:
            print(f"Voice components setup failed: {e}")
            self.tts_engine = None
            self.speech_recognizer = None
    
    def setup_ui(self):
        """Setup the enhanced mobile app UI"""
        
        # Header
        header_frame = tk.Frame(self.root, bg='#4CAF50', height=120)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame, 
            text="🌾 Enhanced Agricultural\\nAssistant with Roadmap", 
            bg='#4CAF50', 
            fg='white', 
            font=('Arial', 16, 'bold')
        )
        title_label.pack(expand=True)
        
        # Language and feature indicators
        lang_frame = tk.Frame(self.root, bg='#f0f8f0')
        lang_frame.pack(fill='x', padx=10, pady=5)
        
        tk.Label(lang_frame, text="Language / भाषा:", bg='#f0f8f0', font=('Arial', 10)).pack(side='left')
        
        self.language_var = tk.StringVar(value="english")
        language_combo = ttk.Combobox(
            lang_frame, 
            textvariable=self.language_var,
            values=["english", "hindi"],
            state="readonly",
            width=12
        )
        language_combo.pack(side='right')
        language_combo.bind('<<ComboboxSelected>>', self.on_language_change)
        
        # Features indicator
        features_frame = tk.Frame(self.root, bg='#e8f5e8', pady=5)
        features_frame.pack(fill='x', padx=10)
        
        features_label = tk.Label(
            features_frame,
            text="✅ Roadmaps ✅ Cost Analysis ✅ Voice Chat ✅ Fertilizer Schedules",
            bg='#e8f5e8',
            font=('Arial', 9),
            fg='#2E7D32'
        )
        features_label.pack()
        
        # Notebook for tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(expand=True, fill='both', padx=10, pady=10)
        
        # Create enhanced tabs
        self.create_enhanced_production_tab()
        self.create_enhanced_assistance_tab()
        
    def create_enhanced_production_tab(self):
        """Create enhanced crop production tab with roadmap"""
        production_frame = ttk.Frame(self.notebook)
        self.notebook.add(production_frame, text="🌱 Crop Roadmap")
        
        # Info label
        info_label = tk.Label(
            production_frame,
            text="Complete Crop Roadmap with Schedules, Costs & Varieties",
            font=('Arial', 12, 'bold'),
            fg='#4CAF50',
            bg='#f0f8f0'
        )
        info_label.pack(pady=10)
        
        # Location input section
        location_frame = ttk.LabelFrame(production_frame, text="📍 Farm Location", padding=10)
        location_frame.pack(fill='x', padx=10, pady=5)
        
        # Latitude
        lat_frame = ttk.Frame(location_frame)
        lat_frame.pack(fill='x', pady=2)
        ttk.Label(lat_frame, text="Latitude:").pack(side='left')
        self.latitude_var = tk.StringVar(value="23.3441")
        ttk.Entry(lat_frame, textvariable=self.latitude_var, width=15).pack(side='right')
        
        # Longitude
        lon_frame = ttk.Frame(location_frame)
        lon_frame.pack(fill='x', pady=2)
        ttk.Label(lon_frame, text="Longitude:").pack(side='left')
        self.longitude_var = tk.StringVar(value="85.3096")
        ttk.Entry(lon_frame, textvariable=self.longitude_var, width=15).pack(side='right')
        
        # Get location button
        get_location_btn = ttk.Button(
            location_frame,
            text="📍 Use Current Location",
            command=self.get_current_location
        )
        get_location_btn.pack(pady=5)
        
        # Analyze button
        analyze_btn = ttk.Button(
            production_frame,
            text="🚀 Get Complete Crop Roadmap & Cost Analysis",
            command=self.analyze_comprehensive_crop_production
        )
        analyze_btn.pack(pady=15)
        
        # Status label
        self.production_status = tk.Label(
            production_frame,
            text="Ready for comprehensive crop analysis",
            font=('Arial', 10),
            fg='#666'
        )
        self.production_status.pack(pady=5)
        
        # Enhanced result area with tabs
        self.result_notebook = ttk.Notebook(production_frame)
        self.result_notebook.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Create result tabs
        self.create_result_tabs()
        
    def create_result_tabs(self):
        """Create tabs for different result views"""
        
        # Overview tab
        self.overview_frame = ttk.Frame(self.result_notebook)
        self.result_notebook.add(self.overview_frame, text="📊 Overview")
        
        self.overview_result = scrolledtext.ScrolledText(
            self.overview_frame, 
            height=12, 
            wrap=tk.WORD,
            font=('Arial', 9)
        )
        self.overview_result.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Roadmap tab
        self.roadmap_frame = ttk.Frame(self.result_notebook)
        self.result_notebook.add(self.roadmap_frame, text="🗓️ Schedule")
        
        self.roadmap_result = scrolledtext.ScrolledText(
            self.roadmap_frame,
            height=12,
            wrap=tk.WORD,
            font=('Arial', 9)
        )
        self.roadmap_result.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Costs tab
        self.costs_frame = ttk.Frame(self.result_notebook)
        self.result_notebook.add(self.costs_frame, text="💰 Costs")
        
        self.costs_result = scrolledtext.ScrolledText(
            self.costs_frame,
            height=12,
            wrap=tk.WORD,
            font=('Arial', 9)
        )
        self.costs_result.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Varieties tab
        self.varieties_frame = ttk.Frame(self.result_notebook)
        self.result_notebook.add(self.varieties_frame, text="🌾 Varieties")
        
        self.varieties_result = scrolledtext.ScrolledText(
            self.varieties_frame,
            height=12,
            wrap=tk.WORD,
            font=('Arial', 9)
        )
        self.varieties_result.pack(fill='both', expand=True, padx=5, pady=5)
        
    def create_enhanced_assistance_tab(self):
        """Create enhanced assistance tab with voice and roadmap queries"""
        assistance_frame = ttk.Frame(self.notebook)
        self.notebook.add(assistance_frame, text="🤝 Smart Assistant")
        
        # Info
        info_label = tk.Label(
            assistance_frame,
            text="Ask about fertilizers, costs, schedules, varieties & more",
            font=('Arial', 12, 'bold'),
            fg='#4CAF50'
        )
        info_label.pack(pady=10)
        
        # Assistance type selection
        type_frame = ttk.LabelFrame(assistance_frame, text="Choose Assistance Type", padding=10)
        type_frame.pack(fill='x', padx=10, pady=5)
        
        # Enhanced buttons with new features
        text_btn = ttk.Button(
            type_frame,
            text="💬 Text Chat\\n(Roadmap Queries)",
            command=lambda: self.select_assistance_type('text')
        )
        text_btn.grid(row=0, column=0, padx=5, pady=5, sticky='ew')
        
        voice_btn = ttk.Button(
            type_frame,
            text="🎤 Voice Assistant\\n(Speech + TTS)",
            command=lambda: self.select_assistance_type('voice')
        )
        voice_btn.grid(row=0, column=1, padx=5, pady=5, sticky='ew')
        
        image_btn = ttk.Button(
            type_frame,
            text="📸 Image Analysis\\n(Plant Disease)",
            command=lambda: self.select_assistance_type('image')
        )
        image_btn.grid(row=0, column=2, padx=5, pady=5, sticky='ew')
        
        type_frame.columnconfigure(0, weight=1)
        type_frame.columnconfigure(1, weight=1)
        type_frame.columnconfigure(2, weight=1)
        
        # Quick query buttons
        quick_frame = ttk.LabelFrame(assistance_frame, text="Quick Queries", padding=5)
        quick_frame.pack(fill='x', padx=10, pady=5)
        
        quick_queries = [
            ("🧪 Fertilizers", "What fertilizers should I use?"),
            ("💰 Costs", "What are the cultivation costs?"),
            ("🗓️ Schedule", "When should I plant my crop?"),
            ("🌾 Varieties", "Which seed varieties are best?")
        ]
        
        for i, (btn_text, query) in enumerate(quick_queries):
            btn = ttk.Button(
                quick_frame,
                text=btn_text,
                command=lambda q=query: self.send_quick_query(q)
            )
            btn.grid(row=i//2, column=i%2, padx=5, pady=2, sticky='ew')
        
        quick_frame.columnconfigure(0, weight=1)
        quick_frame.columnconfigure(1, weight=1)
        
        # Dynamic content area
        self.assistance_content = ttk.Frame(assistance_frame)
        self.assistance_content.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Initially show help message
        self.show_assistance_help()
        
    def show_assistance_help(self):
        """Show initial assistance help"""
        for widget in self.assistance_content.winfo_children():
            widget.destroy()
            
        help_label = tk.Label(
            self.assistance_content,
            text="Select assistance type above or use quick queries\\nfor fertilizer, cost, schedule, and variety information",
            font=('Arial', 11),
            fg='#666',
            justify='center'
        )
        help_label.pack(expand=True)
        
    def select_assistance_type(self, assistance_type):
        """Select assistance type and show appropriate interface"""
        self.current_assistance_type = assistance_type
        
        # Clear content area
        for widget in self.assistance_content.winfo_children():
            widget.destroy()
        
        if assistance_type == 'text':
            self.setup_enhanced_text_assistance()
        elif assistance_type == 'voice':
            self.setup_enhanced_voice_assistance()
        elif assistance_type == 'image':
            self.setup_image_assistance()
    
    def setup_enhanced_text_assistance(self):
        """Setup enhanced text assistance with roadmap queries"""
        # Chat messages area
        self.text_messages = scrolledtext.ScrolledText(
            self.assistance_content,
            height=8,
            wrap=tk.WORD,
            font=('Arial', 10),
            state='disabled'
        )
        self.text_messages.pack(fill='both', expand=True, pady=5)
        
        # Input area with suggestions
        input_frame = ttk.Frame(self.assistance_content)
        input_frame.pack(fill='x', pady=5)
        
        self.text_entry = ttk.Entry(input_frame, font=('Arial', 10))
        self.text_entry.pack(side='left', fill='x', expand=True)
        self.text_entry.bind('<Return>', lambda e: self.send_text_message())
        
        send_btn = ttk.Button(
            input_frame,
            text="Send",
            command=self.send_text_message
        )
        send_btn.pack(side='right', padx=(5, 0))
        
        # Suggested queries
        suggestions_frame = ttk.Frame(self.assistance_content)
        suggestions_frame.pack(fill='x', pady=5)
        
        tk.Label(suggestions_frame, text="Try asking:", font=('Arial', 9)).pack(anchor='w')
        
        suggestions = [
            "What fertilizers do I need for rice?",
            "How much will it cost to grow wheat?",
            "What is the planting schedule for maize?",
            "Which seed varieties are most profitable?"
        ]
        
        for suggestion in suggestions:
            btn = tk.Button(
                suggestions_frame,
                text=suggestion,
                font=('Arial', 8),
                relief='flat',
                bg='#f0f0f0',
                fg='#666',
                command=lambda s=suggestion: self.use_suggestion(s)
            )
            btn.pack(anchor='w', pady=1)
        
        # Add welcome message
        self.add_text_message(
            "Hello! I can help with fertilizer recommendations, cost analysis, "
            "planting schedules, and seed varieties. What would you like to know?", 
            False
        )
    
    def setup_enhanced_voice_assistance(self):
        """Setup enhanced voice assistance with TTS and STT"""
        # Voice messages area
        self.voice_messages = scrolledtext.ScrolledText(
            self.assistance_content,
            height=8,
            wrap=tk.WORD,
            font=('Arial', 10),
            state='disabled'
        )
        self.voice_messages.pack(fill='both', expand=True, pady=5)
        
        # Voice controls
        voice_controls_frame = ttk.Frame(self.assistance_content)
        voice_controls_frame.pack(fill='x', pady=5)
        
        self.record_btn = ttk.Button(
            voice_controls_frame,
            text="🎤 Start Recording",
            command=self.start_voice_recording
        )
        self.record_btn.pack(side='left', padx=2)
        
        self.stop_btn = ttk.Button(
            voice_controls_frame,
            text="⏹️ Stop",
            command=self.stop_voice_recording,
            state='disabled'
        )
        self.stop_btn.pack(side='left', padx=2)
        
        self.speak_btn = ttk.Button(
            voice_controls_frame,
            text="🔊 Test TTS",
            command=self.test_text_to_speech
        )
        self.speak_btn.pack(side='right', padx=2)
        
        # Voice status
        self.voice_status = tk.Label(
            self.assistance_content,
            text="Voice assistant ready",
            font=('Arial', 9),
            fg='#666'
        )
        self.voice_status.pack(pady=5)
        
        # Text input for voice response
        text_input_frame = ttk.Frame(self.assistance_content)
        text_input_frame.pack(fill='x', pady=5)
        
        self.voice_text_entry = ttk.Entry(text_input_frame, font=('Arial', 10))
        self.voice_text_entry.pack(side='left', fill='x', expand=True)
        self.voice_text_entry.bind('<Return>', lambda e: self.send_voice_text_message())
        
        speak_send_btn = ttk.Button(
            text_input_frame,
            text="Send & Speak",
            command=self.send_voice_text_message
        )
        speak_send_btn.pack(side='right', padx=(5, 0))
        
        # Add welcome message
        welcome_msg = "Voice assistant activated! You can speak your questions or type for voice response."
        self.add_voice_message(welcome_msg, False)
        
        # Speak welcome message
        if self.tts_engine:
            threading.Thread(target=lambda: self.speak_text(welcome_msg), daemon=True).start()
    
    def setup_image_assistance(self):
        """Setup image assistance interface"""
        # Image selection
        select_btn = ttk.Button(
            self.assistance_content,
            text="📁 Select Plant Image",
            command=self.select_image
        )
        select_btn.pack(pady=10)
        
        # Image preview
        self.image_label = ttk.Label(self.assistance_content, text="No image selected")
        self.image_label.pack(pady=5)
        
        # Analyze button
        analyze_btn = ttk.Button(
            self.assistance_content,
            text="🔍 Analyze Plant Health",
            command=self.analyze_image
        )
        analyze_btn.pack(pady=5)
        
        # Results
        self.image_result = scrolledtext.ScrolledText(
            self.assistance_content,
            height=6,
            wrap=tk.WORD,
            font=('Arial', 10)
        )
        self.image_result.pack(fill='both', expand=True, pady=5)
    
    def get_current_location(self):
        """Simulate getting current location"""
        import random
        lat = round(random.uniform(22.0, 25.0), 4)
        lon = round(random.uniform(83.0, 87.0), 4)
        
        self.latitude_var.set(str(lat))
        self.longitude_var.set(str(lon))
        
        messagebox.showinfo("Location", f"Location set to: {lat}, {lon}\\n(Simulated for demo)")
    
    def analyze_comprehensive_crop_production(self):
        """Analyze crop production with complete roadmap"""
        try:
            latitude = float(self.latitude_var.get())
            longitude = float(self.longitude_var.get())
        except ValueError:
            messagebox.showerror("Error", "Please enter valid coordinates")
            return
        
        self.production_status.config(text="Analyzing... Please wait", fg='blue')
        
        # Clear all result tabs
        for result_widget in [self.overview_result, self.roadmap_result, self.costs_result, self.varieties_result]:
            result_widget.delete(1.0, tk.END)
            result_widget.insert(tk.END, "🔄 Fetching comprehensive analysis...\\n")
        
        def make_request():
            try:
                response = requests.post(
                    f"http://localhost:5000/api/comprehensive-analysis",
                    json={
                        "latitude": latitude,
                        "longitude": longitude
                    },
                    timeout=30
                )
                
                result = response.json()
                
                if result.get('success'):
                    self.root.after(0, lambda: self.display_comprehensive_results(result))
                else:
                    self.root.after(0, lambda: self.display_error(f"Analysis failed: {result.get('error')}"))
                    
            except requests.RequestException as e:
                self.root.after(0, lambda: self.display_error(f"Connection error: {e}"))
            except Exception as e:
                self.root.after(0, lambda: self.display_error(f"Error: {e}"))
        
        threading.Thread(target=make_request, daemon=True).start()
    
    def display_comprehensive_results(self, result):
        """Display comprehensive results across multiple tabs"""
        prediction = result['prediction']
        roadmap = result.get('roadmap', {})
        analysis = result.get('detailed_analysis', {})
        
        # Overview tab
        overview_text = f"""
🌾 CROP RECOMMENDATION ANALYSIS
{'='*40}

📍 LOCATION ANALYSIS:
Coordinates: {result.get('sources', {}).get('coordinates', {}).get('latitude', 'N/A')}, {result.get('sources', {}).get('coordinates', {}).get('longitude', 'N/A')}
Analysis Time: {result.get('sources', {}).get('timestamp', 'N/A')[:19]}

🎯 PRIMARY RECOMMENDATION:
Crop: {prediction['primary_crop'].upper()}
Confidence: {prediction['confidence']}%
Expected Yield: {prediction['yield_forecast']} tons/hectare
Profit Estimate: ₹{prediction['profit_estimate']:,}
Risk Level: {prediction['risk_level']}

🏆 TOP 3 ALTERNATIVES:"""
        
        for i, rec in enumerate(prediction.get('top_3_recommendations', []), 1):
            overview_text += f"\\n{i}. {rec['crop'].capitalize()} ({rec['confidence']}%)"
        
        overview_text += f"""

💰 FINANCIAL SUMMARY:
Total Investment: ₹{analysis.get('profit_analysis', {}).get('total_cost', 0):,}
Expected Revenue: ₹{analysis.get('profit_analysis', {}).get('gross_income', 0):,}
Net Profit: ₹{analysis.get('profit_analysis', {}).get('net_profit', 0):,}
ROI: {analysis.get('profit_analysis', {}).get('roi_percentage', 0)}%

✅ Analysis completed successfully!
"""
        
        self.overview_result.delete(1.0, tk.END)
        self.overview_result.insert(tk.END, overview_text)
        
        # Roadmap/Schedule tab
        roadmap_text = f"""
📅 COMPLETE PLANTING SCHEDULE FOR {prediction['primary_crop'].upper()}
{'='*50}

🗓️ CULTIVATION TIMELINE:
"""
        
        for item in analysis.get('cultivation_timeline', []):
            roadmap_text += f"""
📍 {item['timing']}: {item['stage']}
   Activity: {item['activity']}
"""
        
        roadmap_text += f"""

🧪 FERTILIZER PROGRAM:
"""
        
        for fert in analysis.get('fertilizer_program', []):
            roadmap_text += f"""
• {fert['type']}: {fert['quantity']}
  Timing: {fert['timing']}
  Cost: ₹{fert['cost_per_50kg']}/50kg bag
"""
        
        self.roadmap_result.delete(1.0, tk.END)
        self.roadmap_result.insert(tk.END, roadmap_text)
        
        # Costs tab
        costs_text = f"""
💰 DETAILED COST BREAKDOWN
{'='*30}

📊 CULTIVATION COSTS:
"""
        
        cost_breakdown = analysis.get('cost_breakdown', {})
        for item, cost in cost_breakdown.items():
            if item != 'total':
                costs_text += f"• {item.capitalize()}: ₹{cost:,}\\n"
        
        costs_text += f"\\n💵 TOTAL COST: ₹{cost_breakdown.get('total', 0):,}\\n\\n"
        
        costs_text += f"""
💹 PROFIT ANALYSIS:
• Break-even Yield: {analysis.get('profit_analysis', {}).get('break_even_yield', 0)} tons/ha
• Profit Margin: {analysis.get('profit_analysis', {}).get('profit_margin', 0)}%
• Return on Investment: {analysis.get('profit_analysis', {}).get('roi_percentage', 0)}%

📈 MARKET INFORMATION:
• Current Price: ₹{analysis.get('market_information', {}).get('current_price', 0)}/quintal
• Price Trend: {analysis.get('market_information', {}).get('price_trend', 'N/A')}
• Market Demand: {analysis.get('market_information', {}).get('demand', 'N/A')}
• Price Forecast: {analysis.get('market_information', {}).get('price_forecast', 'N/A')}
"""
        
        self.costs_result.delete(1.0, tk.END)
        self.costs_result.insert(tk.END, costs_text)
        
        # Varieties tab
        varieties_text = f"""
🌾 RECOMMENDED SEED VARIETIES
{'='*32}

🌱 AVAILABLE OPTIONS:
"""
        
        for variety in analysis.get('recommended_varieties', []):
            varieties_text += f"""
🔹 {variety['name']}
   Duration: {variety['duration']}
   Expected Yield: {variety['yield']}
   Seed Cost: ₹{variety['cost_per_kg']}/kg
   
"""
        
        varieties_text += f"""
💡 SELECTION TIPS:
• Consider local climate conditions
• Balance between yield and disease resistance
• Factor in market demand for variety
• Consult local agricultural extension officer

🛒 SEED REQUIREMENT:
• Recommended quantity: 25-30 kg per hectare
• Total seed cost: ₹875 - ₹1,350 per hectare
• Always buy certified seeds from authorized dealers
"""
        
        self.varieties_result.delete(1.0, tk.END)
        self.varieties_result.insert(tk.END, varieties_text)
        
        self.production_status.config(text="Analysis completed successfully!", fg='green')
    
    def display_error(self, error_msg):
        """Display error message"""
        for result_widget in [self.overview_result, self.roadmap_result, self.costs_result, self.varieties_result]:
            result_widget.delete(1.0, tk.END)
            result_widget.insert(tk.END, f"❌ {error_msg}")
        
        self.production_status.config(text="Analysis failed", fg='red')
    
    def send_quick_query(self, query):
        """Send a quick query"""
        if hasattr(self, 'current_assistance_type'):
            if self.current_assistance_type == 'text':
                self.text_entry.insert(0, query)
                self.send_text_message()
            elif self.current_assistance_type == 'voice':
                self.voice_text_entry.insert(0, query)
                self.send_voice_text_message()
        else:
            messagebox.showinfo("Info", "Please select an assistance type first")
    
    def use_suggestion(self, suggestion):
        """Use a suggested query"""
        if hasattr(self, 'text_entry'):
            self.text_entry.delete(0, tk.END)
            self.text_entry.insert(0, suggestion)
    
    def send_text_message(self):
        """Send text message"""
        if not hasattr(self, 'text_entry'):
            return
            
        message = self.text_entry.get().strip()
        if not message:
            return
        
        self.text_entry.delete(0, tk.END)
        self.add_text_message(message, True)
        
        def make_request():
            try:
                response = requests.post(
                    f"{self.api_base}/enhanced-assistance",
                    json={
                        "type": "text",
                        "content": message,
                        "language": self.current_language
                    },
                    timeout=10
                )
                
                result = response.json()
                if result.get('success'):
                    self.root.after(0, lambda: self.add_text_message(result['response'], False))
                else:
                    self.root.after(0, lambda: self.add_text_message("Sorry, I encountered an error.", False))
                    
            except Exception as e:
                self.root.after(0, lambda: self.add_text_message(f"Connection error: {e}", False))
        
        threading.Thread(target=make_request, daemon=True).start()
    
    def start_voice_recording(self):
        """Start voice recording"""
        if not self.speech_recognizer:
            messagebox.showwarning("Warning", "Voice recognition not available")
            return
        
        self.record_btn.config(state='disabled')
        self.stop_btn.config(state='normal')
        self.voice_status.config(text="🎤 Listening... Speak now!", fg='red')
        
        def record_audio():
            try:
                with self.microphone as source:
                    self.speech_recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    audio = self.speech_recognizer.listen(source, timeout=10, phrase_time_limit=10)
                
                transcript = self.speech_recognizer.recognize_google(audio)
                
                self.root.after(0, lambda: self.process_voice_transcript(transcript))
                
            except sr.UnknownValueError:
                self.root.after(0, lambda: self.voice_recording_error("Could not understand audio"))
            except sr.RequestError as e:
                self.root.after(0, lambda: self.voice_recording_error(f"Recognition service error: {e}"))
            except Exception as e:
                self.root.after(0, lambda: self.voice_recording_error(f"Recording error: {e}"))
        
        threading.Thread(target=record_audio, daemon=True).start()
    
    def stop_voice_recording(self):
        """Stop voice recording"""
        self.record_btn.config(state='normal')
        self.stop_btn.config(state='disabled')
        self.voice_status.config(text="Voice recording stopped", fg='black')
    
    def voice_recording_error(self, error_msg):
        """Handle voice recording error"""
        self.voice_status.config(text=f"❌ {error_msg}", fg='red')
        self.stop_voice_recording()
    
    def process_voice_transcript(self, transcript):
        """Process voice transcript"""
        self.add_voice_message(f"🎤 You said: {transcript}", True)
        self.stop_voice_recording()
        
        def make_request():
            try:
                response = requests.post(
                    f"{self.api_base}/enhanced-assistance",
                    json={
                        "type": "voice",
                        "content": transcript,
                        "language": self.current_language
                    },
                    timeout=10
                )
                
                result = response.json()
                if result.get('success'):
                    response_text = result['response']
                    self.root.after(0, lambda: self.add_voice_message(response_text, False))
                    
                    # Speak the response
                    if self.tts_engine and result.get('tts_enabled'):
                        threading.Thread(target=lambda: self.speak_text(response_text), daemon=True).start()
                else:
                    self.root.after(0, lambda: self.add_voice_message("Sorry, I could not process that.", False))
                    
            except Exception as e:
                self.root.after(0, lambda: self.add_voice_message(f"Error: {e}", False))
        
        threading.Thread(target=make_request, daemon=True).start()
    
    def send_voice_text_message(self):
        """Send text message with voice response"""
        if not hasattr(self, 'voice_text_entry'):
            return
            
        message = self.voice_text_entry.get().strip()
        if not message:
            return
        
        self.voice_text_entry.delete(0, tk.END)
        self.add_voice_message(message, True)
        
        def make_request():
            try:
                response = requests.post(
                    f"{self.api_base}/enhanced-assistance",
                    json={
                        "type": "voice",
                        "content": message,
                        "language": self.current_language
                    },
                    timeout=10
                )
                
                result = response.json()
                if result.get('success'):
                    response_text = result['response']
                    self.root.after(0, lambda: self.add_voice_message(response_text, False))
                    
                    # Speak the response
                    if self.tts_engine:
                        threading.Thread(target=lambda: self.speak_text(response_text), daemon=True).start()
                else:
                    self.root.after(0, lambda: self.add_voice_message("Sorry, I encountered an error.", False))
                    
            except Exception as e:
                self.root.after(0, lambda: self.add_voice_message(f"Error: {e}", False))
        
        threading.Thread(target=make_request, daemon=True).start()
    
    def test_text_to_speech(self):
        """Test text-to-speech functionality"""
        if self.tts_engine:
            test_message = "Text to speech is working correctly!"
            threading.Thread(target=lambda: self.speak_text(test_message), daemon=True).start()
            self.voice_status.config(text="🔊 Testing TTS...", fg='blue')
        else:
            messagebox.showwarning("Warning", "Text-to-speech not available")
    
    def speak_text(self, text):
        """Speak text using TTS engine"""
        if self.tts_engine:
            try:
                self.tts_engine.say(text)
                self.tts_engine.runAndWait()
            except Exception as e:
                print(f"TTS Error: {e}")
    
    def add_text_message(self, text, is_user):
        """Add message to text chat"""
        if not hasattr(self, 'text_messages'):
            return
            
        self.text_messages.config(state='normal')
        
        prefix = "You: " if is_user else "Assistant: "
        self.text_messages.insert(tk.END, f"{prefix}{text}\\n\\n")
        
        self.text_messages.config(state='disabled')
        self.text_messages.see(tk.END)
    
    def add_voice_message(self, text, is_user):
        """Add message to voice chat"""
        if not hasattr(self, 'voice_messages'):
            return
            
        self.voice_messages.config(state='normal')
        
        prefix = "You: " if is_user else "Assistant: "
        self.voice_messages.insert(tk.END, f"{prefix}{text}\\n\\n")
        
        self.voice_messages.config(state='disabled')
        self.voice_messages.see(tk.END)
    
    def select_image(self):
        """Select image file"""
        file_path = filedialog.askopenfilename(
            title="Select Plant Image",
            filetypes=[
                ("Image files", "*.jpg *.jpeg *.png *.bmp *.gif"),
                ("All files", "*.*")
            ]
        )
        
        if file_path:
            try:
                # Load and resize image for display
                image = Image.open(file_path)
                image.thumbnail((200, 200))
                
                photo = ImageTk.PhotoImage(image)
                self.image_label.config(image=photo, text="")
                self.image_label.image = photo  # Keep reference
                
                # Store original image for analysis
                with open(file_path, 'rb') as f:
                    self.current_image = base64.b64encode(f.read()).decode('utf-8')
                    
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load image: {e}")
    
    def analyze_image(self):
        """Analyze selected image"""
        if not self.current_image:
            messagebox.showwarning("Warning", "Please select an image first")
            return
        
        self.image_result.delete(1.0, tk.END)
        self.image_result.insert(tk.END, "🔄 Analyzing plant image...\\n")
        
        def make_request():
            try:
                response = requests.post(
                    f"{self.api_base}/enhanced-assistance",
                    json={
                        "type": "image",
                        "content": self.current_image,
                        "language": self.current_language
                    },
                    timeout=15
                )
                
                result = response.json()
                
                if result.get('success'):
                    output = f"""
📸 PLANT ANALYSIS RESULTS
{'='*30}

Condition Detected: {result['condition']}
Confidence Level: {result['confidence']}%

Analysis: {result['analysis']}
"""
                    if result.get('treatment'):
                        output += f"\\nTreatment Advice: {result['treatment']}\\n"
                        
                    self.root.after(0, lambda: self.update_image_result(output))
                else:
                    self.root.after(0, lambda: self.update_image_result("❌ Image analysis failed"))
                    
            except Exception as e:
                self.root.after(0, lambda: self.update_image_result(f"❌ Error: {e}"))
        
        threading.Thread(target=make_request, daemon=True).start()
    
    def update_image_result(self, text):
        """Update image result text"""
        self.image_result.delete(1.0, tk.END)
        self.image_result.insert(tk.END, text)
    
    def on_language_change(self, event=None):
        """Handle language change"""
        self.current_language = self.language_var.get()
    
    def run(self):
        """Run the enhanced mobile app simulator"""
        try:
            # Test connection
            response = requests.get(f"http://localhost:5000/health", timeout=5)
            if response.status_code != 200:
                messagebox.showwarning(
                    "Warning", 
                    "Cannot connect to server. Make sure the server is running:\\n\\npython enhanced_agricultural_system_with_roadmap.py"
                )
        except:
            messagebox.showwarning(
                "Warning",
                "Server not detected. Please start the server first:\\n\\npython enhanced_agricultural_system_with_roadmap.py"
            )
        
        self.root.mainloop()

def main():
    print("📱 Enhanced Agricultural Mobile App Simulator")
    print("New Features:")
    print("✅ Complete crop roadmaps with planting schedules")
    print("✅ Fertilizer recommendations with costs and timing")
    print("✅ Seed variety suggestions with prices")
    print("✅ Comprehensive cost analysis and ROI calculation")
    print("✅ Voice chat with speech-to-text input")
    print("✅ Text-to-speech voice responses")
    print("✅ Enhanced text assistance with farming expertise")
    print("✅ Quick query buttons for common questions")
    print("✅ Multi-tab result display (Overview/Schedule/Costs/Varieties)")
    print()
    print("Voice Requirements:")
    print("• pip install pyttsx3 SpeechRecognition pyaudio")
    print("• Microphone access required for speech input")
    print()
    print("Make sure the main server is running first!")
    print("Run: python enhanced_agricultural_system_with_roadmap.py")
    print()
    
    app = EnhancedMobileAppSimulator()
    app.run()

if __name__ == "__main__":
    main()
'''

with open('enhanced_mobile_app_with_roadmap.py', 'w', encoding='utf-8') as f:
    f.write(enhanced_mobile_app)

print("✅ Enhanced mobile app simulator with roadmap and voice features created!")