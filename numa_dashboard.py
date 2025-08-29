import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import time
import random
from datetime import datetime, timedelta
import json
import math
import threading
import queue
import asyncio
from collections import deque
import speech_recognition as sr
import pyttsx3
import pyaudio
import wave
import smtplib
from email.mime.text import MIMEText
import pygame

# For Raspberry Pi GPIO
try:
    import RPi.GPIO as GPIO
    PI_AVAILABLE = True
except ImportError:
    PI_AVAILABLE = False
    print("RPi.GPIO not available - using simulation mode")

# Configure Streamlit page
st.set_page_config(
    page_title="NUMA - IIT Guwahati Hackathon Demo",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Professional CSS for hackathon presentation
def load_professional_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    /* Global Professional Styling */
    .main {
        font-family: 'Inter', sans-serif;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        min-height: 100vh;
    }

    /* Feature Section Container */
    .feature-section {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(20px);
        border-radius: 20px;
        border: 1px solid rgba(255, 255, 255, 0.3);
        padding: 2.5rem;
        margin: 2rem 0;
        box-shadow: 0 25px 50px rgba(0, 0, 0, 0.15);
        transition: all 0.4s ease;
        position: relative;
        overflow: hidden;
    }

    .feature-section::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 5px;
        background: linear-gradient(90deg, #667eea, #764ba2, #f093fb);
        border-radius: 20px 20px 0 0;
    }

    .feature-section:hover {
        transform: translateY(-5px);
        box-shadow: 0 35px 70px rgba(0, 0, 0, 0.2);
    }

    /* Feature Headers */
    .feature-header {
        font-size: 1.8rem;
        font-weight: 700;
        color: #2d3748;
        margin-bottom: 1rem;
        display: flex;
        align-items: center;
        gap: 0.75rem;
        border-bottom: 2px solid #e2e8f0;
        padding-bottom: 0.75rem;
    }

    .feature-number {
        background: linear-gradient(135deg, #667eea, #764ba2);
        color: white;
        width: 35px;
        height: 35px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 600;
        font-size: 0.9rem;
    }

    /* Status Indicators */
    .status-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        font-weight: 500;
        font-size: 0.85rem;
        margin: 0.25rem 0.5rem 0.25rem 0;
    }

    .status-active {
        background: rgba(16, 185, 129, 0.15);
        color: #059669;
        border: 1px solid rgba(16, 185, 129, 0.3);
    }

    .status-warning {
        background: rgba(245, 158, 11, 0.15);
        color: #d97706;
        border: 1px solid rgba(245, 158, 11, 0.3);
    }

    .status-critical {
        background: rgba(239, 68, 68, 0.15);
        color: #dc2626;
        border: 1px solid rgba(239, 68, 68, 0.3);
    }

    .status-info {
        background: rgba(59, 130, 246, 0.15);
        color: #2563eb;
        border: 1px solid rgba(59, 130, 246, 0.3);
    }

    /* Animated Elements */
    .pulse-animation {
        animation: pulse-glow 2s infinite;
    }

    @keyframes pulse-glow {
        0%, 100% { opacity: 1; transform: scale(1); }
        50% { opacity: 0.7; transform: scale(1.05); }
    }

    .breathing-animation {
        animation: breathe 3s ease-in-out infinite;
    }

    @keyframes breathe {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.02); }
    }

    /* Interactive Buttons */
    .demo-button {
        background: linear-gradient(135deg, #667eea, #764ba2);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.3s ease;
        margin: 0.5rem;
        box-shadow: 0 10px 25px rgba(102, 126, 234, 0.3);
    }

    .demo-button:hover {
        transform: translateY(-3px);
        box-shadow: 0 15px 35px rgba(102, 126, 234, 0.4);
    }

    /* Emergency Alert */
    .emergency-alert {
        background: linear-gradient(135deg, #ef4444, #dc2626);
        color: white;
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        text-align: center;
        font-weight: 600;
        animation: emergency-pulse 1s infinite;
        box-shadow: 0 20px 40px rgba(239, 68, 68, 0.4);
    }

    @keyframes emergency-pulse {
        0% { opacity: 1; box-shadow: 0 20px 40px rgba(239, 68, 68, 0.4); }
        50% { opacity: 0.8; box-shadow: 0 25px 50px rgba(239, 68, 68, 0.6); }
        100% { opacity: 1; box-shadow: 0 20px 40px rgba(239, 68, 68, 0.4); }
    }

    /* Main Title */
    .numa-main-title {
        background: linear-gradient(135deg, #667eea, #764ba2, #f093fb);
        background-size: 300% 300%;
        animation: gradient-shift 8s ease infinite;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 4rem;
        font-weight: 900;
        text-align: center;
        margin: 2rem 0;
        letter-spacing: -2px;
    }

    @keyframes gradient-shift {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    .numa-subtitle {
        text-align: center;
        font-size: 1.4rem;
        color: rgba(255, 255, 255, 0.9);
        margin-bottom: 3rem;
        font-weight: 300;
        letter-spacing: 1px;
    }

    /* Voice Visualization */
    .voice-visual {
        display: flex;
        justify-content: center;
        align-items: center;
        gap: 0.3rem;
        margin: 1rem 0;
    }

    .voice-bar {
        width: 4px;
        background: linear-gradient(to top, #667eea, #764ba2);
        border-radius: 2px;
        animation: voice-wave 1.5s ease-in-out infinite;
    }

    .voice-bar:nth-child(1) { height: 20px; animation-delay: 0s; }
    .voice-bar:nth-child(2) { height: 35px; animation-delay: 0.1s; }
    .voice-bar:nth-child(3) { height: 50px; animation-delay: 0.2s; }
    .voice-bar:nth-child(4) { height: 35px; animation-delay: 0.3s; }
    .voice-bar:nth-child(5) { height: 20px; animation-delay: 0.4s; }

    @keyframes voice-wave {
        0%, 100% { transform: scaleY(1); opacity: 0.7; }
        50% { transform: scaleY(0.3); opacity: 1; }
    }

    /* Metrics Grid */
    .metrics-container {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 1.5rem;
        margin: 1.5rem 0;
    }

    .metric-box {
        background: linear-gradient(145deg, #ffffff, #f8fafc);
        border-radius: 15px;
        padding: 1.5rem;
        text-align: center;
        box-shadow: 0 10px 25px rgba(0, 0, 0, 0.1);
        border-left: 4px solid #667eea;
        transition: all 0.3s ease;
    }

    .metric-box:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 35px rgba(0, 0, 0, 0.15);
    }

    .metric-value {
        font-size: 2.5rem;
        font-weight: 800;
        color: #2d3748;
        margin: 0.5rem 0;
    }

    .metric-label {
        font-size: 0.9rem;
        color: #718096;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        font-weight: 500;
    }

    /* Hardware Status */
    .hardware-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
        gap: 1rem;
        margin: 1rem 0;
    }

    .hardware-item {
        background: rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        padding: 1rem;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2);
    }

    /* Feature Demo Area */
    .demo-area {
        background: rgba(102, 126, 234, 0.05);
        border: 2px dashed rgba(102, 126, 234, 0.2);
        border-radius: 15px;
        padding: 2rem;
        margin: 1.5rem 0;
        text-align: center;
    }

    .demo-active {
        background: rgba(16, 185, 129, 0.1);
        border-color: rgba(16, 185, 129, 0.3);
        animation: demo-highlight 2s infinite;
    }

    @keyframes demo-highlight {
        0%, 100% { box-shadow: 0 0 20px rgba(16, 185, 129, 0.2); }
        50% { box-shadow: 0 0 40px rgba(16, 185, 129, 0.4); }
    }

    /* Progress Indicators */
    .progress-circle {
        width: 100px;
        height: 100px;
        border-radius: 50%;
        background: conic-gradient(#667eea 0deg, #764ba2 180deg, #f0f0f0 180deg);
        display: flex;
        align-items: center;
        justify-content: center;
        margin: 1rem auto;
        font-weight: 600;
        color: #2d3748;
    }
    </style>
    """, unsafe_allow_html=True)

# Enhanced USB Microphone Voice Recognition
class USBVoiceRecognition:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = None
        self.is_listening = False
        self.command_queue = queue.Queue()
        self.tts_engine = None
        self.setup_microphone()
        self.setup_tts()

    def setup_microphone(self):
        """Setup USB microphone specifically"""
        try:
            # List all available microphones
            mic_list = sr.Microphone.list_microphone_names()
            print("Available microphones:", mic_list)

            # Try to find USB microphone
            usb_mic_index = None
            for i, name in enumerate(mic_list):
                if any(keyword in name.lower() for keyword in ['usb', 'external', 'blue', 'samson', 'audio-technica']):
                    usb_mic_index = i
                    print(f"Found USB microphone: {name} at index {i}")
                    break

            # Use USB microphone if found, otherwise default
            if usb_mic_index is not None:
                self.microphone = sr.Microphone(device_index=usb_mic_index)
            else:
                self.microphone = sr.Microphone()  # Default microphone

            # Calibrate for ambient noise
            with self.microphone as source:
                print("Calibrating microphone for ambient noise...")
                self.recognizer.adjust_for_ambient_noise(source, duration=2)
                print("Microphone calibrated!")

        except Exception as e:
            print(f"Microphone setup error: {e}")
            self.microphone = sr.Microphone()

    def setup_tts(self):
        """Setup Text-to-Speech for elder-friendly voice"""
        try:
            self.tts_engine = pyttsx3.init()

            # Configure for elderly users
            self.tts_engine.setProperty('rate', 140)  # Slower speech
            self.tts_engine.setProperty('volume', 0.9)  # Higher volume

            voices = self.tts_engine.getProperty('voices')
            if voices and len(voices) > 1:
                # Try to use female voice if available
                self.tts_engine.setProperty('voice', voices[1].id)

        except Exception as e:
            print(f"TTS setup error: {e}")

    def start_listening(self):
        """Start continuous USB microphone listening"""
        if not self.is_listening and self.microphone:
            self.is_listening = True
            listening_thread = threading.Thread(target=self._listen_continuously)
            listening_thread.daemon = True
            listening_thread.start()
            return True
        return False

    def _listen_continuously(self):
        """Continuous listening loop optimized for USB microphone"""
        print("Starting USB microphone listening...")

        while self.is_listening:
            try:
                with self.microphone as source:
                    # Adjust for ambient noise periodically
                    self.recognizer.adjust_for_ambient_noise(source, duration=0.5)

                    # Listen with optimized settings for USB microphone
                    audio = self.recognizer.listen(
                        source, 
                        timeout=1, 
                        phrase_time_limit=5,
                        snowboy_configuration=None
                    )

                try:
                    # Use Google Speech Recognition
                    command = self.recognizer.recognize_google(audio).lower()

                    if self._is_numa_command(command):
                        self.command_queue.put({
                            'command': command,
                            'timestamp': datetime.now(),
                            'confidence': 'high',
                            'source': 'usb_microphone'
                        })
                        print(f"Command detected: {command}")

                except sr.UnknownValueError:
                    pass  # No speech detected
                except sr.RequestError as e:
                    print(f"Speech recognition error: {e}")

            except Exception as e:
                print(f"Listening error: {e}")
                time.sleep(1)

    def _is_numa_command(self, command):
        """Enhanced command detection"""
        wake_words = [
            'numa', 'hey numa', 'ok numa', 'hi numa',
            'help', 'emergency', 'assist', 'care',
            'lights', 'fan', 'water', 'temperature'
        ]
        return any(wake_word in command for wake_word in wake_words)

    def get_latest_command(self):
        """Get latest voice command"""
        try:
            return self.command_queue.get_nowait()
        except queue.Empty:
            return None

    def speak_response(self, text):
        """Speak response with elder-friendly settings"""
        if self.tts_engine:
            try:
                self.tts_engine.say(text)
                self.tts_engine.runAndWait()
            except Exception as e:
                print(f"TTS error: {e}")

    def stop_listening(self):
        """Stop listening"""
        self.is_listening = False

# Hardware Controller for Raspberry Pi 5
class RaspberryPiController:
    def __init__(self):
        self.pi_available = PI_AVAILABLE
        self.device_states = {
            'fan_speed': 0,
            'pump_active': False,
            'led_brightness': 50,
            'led_color': [255, 255, 255],
            'relay_states': [False, False, False, False],
            'buzzer_active': False
        }
        self.setup_gpio()

    def setup_gpio(self):
        """Setup GPIO pins for Raspberry Pi 5"""
        if self.pi_available:
            GPIO.setmode(GPIO.BCM)
            GPIO.setwarnings(False)

            # Pin assignments for Pi 5
            self.FAN_PIN = 12        # PWM capable pin
            self.PUMP_PIN = 16       # Digital output
            self.LED_PIN = 18        # PWM for brightness
            self.BUZZER_PIN = 20     # Digital output
            self.RELAY_PINS = [22, 24, 26, 19]  # 4-channel relay

            # Setup fan (PWM)
            GPIO.setup(self.FAN_PIN, GPIO.OUT)
            self.fan_pwm = GPIO.PWM(self.FAN_PIN, 1000)
            self.fan_pwm.start(0)

            # Setup pump
            GPIO.setup(self.PUMP_PIN, GPIO.OUT)
            GPIO.output(self.PUMP_PIN, GPIO.LOW)

            # Setup LED (PWM)
            GPIO.setup(self.LED_PIN, GPIO.OUT)
            self.led_pwm = GPIO.PWM(self.LED_PIN, 1000)
            self.led_pwm.start(50)

            # Setup buzzer
            GPIO.setup(self.BUZZER_PIN, GPIO.OUT)
            GPIO.output(self.BUZZER_PIN, GPIO.LOW)

            # Setup relays
            for pin in self.RELAY_PINS:
                GPIO.setup(pin, GPIO.OUT)
                GPIO.output(pin, GPIO.LOW)

    def set_fan_speed(self, speed):
        """Control fan speed 0-100%"""
        self.device_states['fan_speed'] = max(0, min(100, speed))
        if self.pi_available:
            self.fan_pwm.ChangeDutyCycle(self.device_states['fan_speed'])

    def control_pump(self, active, duration=3):
        """Control pump with optional duration"""
        self.device_states['pump_active'] = active
        if self.pi_available:
            GPIO.output(self.PUMP_PIN, GPIO.HIGH if active else GPIO.LOW)

        if active and duration:
            # Auto turn off after duration
            threading.Timer(duration, lambda: self.control_pump(False)).start()

    def set_led_brightness(self, brightness):
        """Control LED brightness 0-100%"""
        self.device_states['led_brightness'] = max(0, min(100, brightness))
        if self.pi_available:
            self.led_pwm.ChangeDutyCycle(self.device_states['led_brightness'])

    def activate_buzzer(self, duration=2):
        """Activate buzzer for alerts"""
        self.device_states['buzzer_active'] = True
        if self.pi_available:
            GPIO.output(self.BUZZER_PIN, GPIO.HIGH)

        # Auto turn off after duration
        threading.Timer(duration, lambda: self._deactivate_buzzer()).start()

    def _deactivate_buzzer(self):
        """Deactivate buzzer"""
        self.device_states['buzzer_active'] = False
        if self.pi_available:
            GPIO.output(self.BUZZER_PIN, GPIO.LOW)

    def control_relay(self, relay_num, state):
        """Control specific relay"""
        if 0 <= relay_num < 4:
            self.device_states['relay_states'][relay_num] = state
            if self.pi_available:
                GPIO.output(self.RELAY_PINS[relay_num], GPIO.HIGH if state else GPIO.LOW)

    def emergency_mode(self):
        """Activate emergency mode"""
        self.set_led_brightness(100)  # Full brightness
        self.activate_buzzer(5)  # 5 second alert
        # Flash LED for emergency
        for _ in range(10):
            self.set_led_brightness(100)
            time.sleep(0.2)
            self.set_led_brightness(0)
            time.sleep(0.2)
        self.set_led_brightness(100)

    def cleanup(self):
        """Cleanup GPIO on exit"""
        if self.pi_available:
            GPIO.cleanup()

# Advanced Sensor Simulator with Realistic Patterns
class AdvancedSensorSimulator:
    def __init__(self):
        self.base_patterns = self._initialize_patterns()
        self.sensor_history = deque(maxlen=1440)  # 24 hours of minute data
        self.anomaly_probability = 0.05

    def _initialize_patterns(self):
        return {
            'temperature': {'base': 22, 'range': 6, 'offset': 6},
            'humidity': {'base': 50, 'range': 25, 'inverse_temp': True},
            'heart_rate': {'base': 72, 'activity_factor': 1.5},
            'activity': {'sleep_hours': [23, 24, 1, 2, 3, 4, 5, 6], 'active_hours': [7, 8, 9, 18, 19, 20]},
            'motion': {'base_probability': 0.3, 'sleep_reduction': 0.9}
        }

    def get_comprehensive_sensor_data(self):
        """Get realistic sensor data with patterns and anomalies"""
        current_time = datetime.now()
        hour = current_time.hour
        minute = current_time.minute

        # Environmental sensors with daily patterns
        temp_cycle = math.sin((hour - 6) * math.pi / 12)
        temperature = self.base_patterns['temperature']['base'] +                      self.base_patterns['temperature']['range'] * temp_cycle * 0.7 +                      random.uniform(-2, 2)

        # Humidity inversely related to temperature
        humidity_base = 60 - (temperature - 22) * 1.5
        humidity = max(30, min(80, humidity_base + random.uniform(-8, 8)))

        # Light based on time with realistic indoor patterns
        if 6 <= hour <= 18:
            light_base = 300 + 400 * math.sin((hour - 6) * math.pi / 12)
        else:
            light_base = 50 + random.uniform(0, 100)  # Artificial lighting
        light_level = max(0, light_base + random.uniform(-100, 100))

        # Activity level with realistic daily rhythm
        if hour in self.base_patterns['activity']['sleep_hours']:
            activity_base = 1
        elif hour in self.base_patterns['activity']['active_hours']:
            activity_base = 7
        else:
            activity_base = 4

        activity_level = max(1, min(10, activity_base + random.randint(-2, 3)))

        # Heart rate correlated with activity
        hr_base = self.base_patterns['heart_rate']['base'] +                  (activity_level * self.base_patterns['heart_rate']['activity_factor'])
        heart_rate = max(50, min(120, hr_base + random.uniform(-8, 12)))

        # Motion detection based on activity
        motion_prob = self.base_patterns['motion']['base_probability']
        if hour in self.base_patterns['activity']['sleep_hours']:
            motion_prob *= self.base_patterns['motion']['sleep_reduction']

        motion_detected = random.random() < motion_prob

        # Air quality with some variance
        air_quality = max(0, min(100, 80 + random.uniform(-15, 15)))

        # Sound level based on activity and time
        if hour in self.base_patterns['activity']['sleep_hours']:
            sound_base = 25
        else:
            sound_base = 35 + (activity_level * 2)

        sound_level = max(20, sound_base + random.uniform(-10, 15))

        # Introduce occasional anomalies
        if random.random() < self.anomaly_probability:
            # Simulate health anomaly
            if random.choice([True, False]):
                heart_rate = max(heart_rate, 95 + random.uniform(0, 25))
            else:
                activity_level = max(1, activity_level - random.randint(3, 5))

        sensor_data = {
            'timestamp': current_time,
            'temperature': round(temperature, 1),
            'humidity': round(humidity, 1),
            'light_level': int(light_level),
            'air_quality': int(air_quality),
            'heart_rate': int(heart_rate),
            'activity_level': activity_level,
            'motion_detected': motion_detected,
            'sound_level': round(sound_level, 1),
            'comfort_score': self._calculate_comfort_score(temperature, humidity, light_level, air_quality),
            'health_status': self._assess_health_status(heart_rate, activity_level)
        }

        self.sensor_history.append(sensor_data)
        return sensor_data

    def _calculate_comfort_score(self, temp, humidity, light, air_quality):
        """Calculate comfort score 1-10"""
        score = 5.0

        # Temperature comfort (20-25°C optimal)
        if 20 <= temp <= 25:
            score += 1.5
        elif 18 <= temp <= 27:
            score += 0.5

        # Humidity comfort (40-60% optimal)
        if 40 <= humidity <= 60:
            score += 1.0
        elif 35 <= humidity <= 70:
            score += 0.3

        # Light comfort (200-600 lux optimal)
        if 200 <= light <= 600:
            score += 1.0
        elif 100 <= light <= 800:
            score += 0.5

        # Air quality (>70 good)
        if air_quality > 80:
            score += 1.5
        elif air_quality > 60:
            score += 0.5

        return min(10, round(score, 1))

    def _assess_health_status(self, heart_rate, activity_level):
        """Assess health status"""
        if 60 <= heart_rate <= 100 and activity_level >= 4:
            return "Excellent"
        elif 50 <= heart_rate <= 110 and activity_level >= 2:
            return "Good"
        elif 45 <= heart_rate <= 120:
            return "Fair"
        else:
            return "Needs Attention"

    def get_historical_data(self, hours=24):
        """Get historical sensor data"""
        if not self.sensor_history:
            return []

        cutoff_time = datetime.now() - timedelta(hours=hours)
        return [data for data in self.sensor_history if data['timestamp'] > cutoff_time]

# NUMA Feature Implementations
class NUMAFeatures:
    def __init__(self, hardware, voice, sensors):
        self.hardware = hardware
        self.voice = voice
        self.sensors = sensors
        self.feature_states = {}
        self.notifications = []

    # Feature 1: Ambient Emotional Awareness
    def ambient_emotional_awareness(self):
        """Mood lighting based on environmental comfort"""
        sensor_data = self.sensors.get_comprehensive_sensor_data()
        comfort_score = sensor_data['comfort_score']

        # Determine mood and lighting
        if comfort_score >= 8:
            mood = "Very Content"
            color = "#10b981"  # Green
            brightness = 70
        elif comfort_score >= 6:
            mood = "Comfortable" 
            color = "#3b82f6"  # Blue
            brightness = 60
        elif comfort_score >= 4:
            mood = "Neutral"
            color = "#f59e0b"  # Yellow
            brightness = 50
        else:
            mood = "Needs Attention"
            color = "#ef4444"  # Red
            brightness = 80

        # Apply lighting
        self.hardware.set_led_brightness(brightness)

        self.feature_states['emotional_awareness'] = {
            'mood': mood,
            'color': color,
            'brightness': brightness,
            'comfort_score': comfort_score,
            'factors': {
                'temperature': sensor_data['temperature'],
                'humidity': sensor_data['humidity'],
                'air_quality': sensor_data['air_quality'],
                'light_level': sensor_data['light_level']
            }
        }

        return self.feature_states['emotional_awareness']

    # Feature 2: Wellness/Hydration & Health Reminders
    def wellness_hydration_reminders(self):
        """Smart hydration and health reminders"""
        current_time = datetime.now()

        # Hydration logic
        last_hydration = self.feature_states.get('last_hydration', current_time - timedelta(hours=3))
        hours_since_hydration = (current_time - last_hydration).total_seconds() / 3600

        reminder_needed = hours_since_hydration >= 2

        if reminder_needed:
            # Activate pump and voice reminder
            self.hardware.control_pump(True, duration=3)
            self.voice.speak_response("Time for some water! I've prepared it for you.")
            self.hardware.set_led_brightness(80)  # Bright reminder

            self.feature_states['last_hydration'] = current_time

        daily_intake = self.feature_states.get('daily_water_intake', 0)
        if reminder_needed:
            daily_intake += 1
            self.feature_states['daily_water_intake'] = daily_intake

        return {
            'reminder_triggered': reminder_needed,
            'hours_since_last': round(hours_since_hydration, 1),
            'daily_intake': daily_intake,
            'target_intake': 8,
            'hydration_percentage': min(100, (daily_intake / 8) * 100),
            'next_reminder': current_time + timedelta(hours=2)
        }

    # Feature 3: Proactive Energy Saver
    def proactive_energy_saver(self):
        """Intelligent energy optimization"""
        sensor_data = self.sensors.get_comprehensive_sensor_data()

        energy_actions = []
        savings = 0

        # No motion detected - reduce devices
        if not sensor_data['motion_detected']:
            inactivity_time = self.feature_states.get('inactivity_start', datetime.now())
            inactive_minutes = (datetime.now() - inactivity_time).total_seconds() / 60

            if inactive_minutes > 15:  # 15 minutes of inactivity
                if self.hardware.device_states['fan_speed'] > 0:
                    self.hardware.set_fan_speed(0)
                    energy_actions.append("Fan turned off - no activity detected")
                    savings += 25  # Watts saved

                if self.hardware.device_states['led_brightness'] > 30:
                    self.hardware.set_led_brightness(30)
                    energy_actions.append("Lights dimmed - room unoccupied")
                    savings += 10

                self.voice.speak_response("I've optimized energy usage while you're away.")
        else:
            self.feature_states['inactivity_start'] = datetime.now()

        # High temperature - optimize fan usage
        if sensor_data['temperature'] > 26:
            optimal_fan_speed = min(80, (sensor_data['temperature'] - 22) * 20)
            self.hardware.set_fan_speed(optimal_fan_speed)
            energy_actions.append(f"Fan optimized to {optimal_fan_speed}% for temperature {sensor_data['temperature']}°C")

        # Time-based optimization
        hour = datetime.now().hour
        if hour < 7 or hour > 22:  # Off-peak hours
            energy_actions.append("Off-peak mode: Reduced power consumption")
            savings += 15

        return {
            'actions_taken': energy_actions,
            'estimated_savings_watts': savings,
            'daily_savings_inr': round(savings * 24 * 0.008, 2),  # ₹0.008 per Wh
            'efficiency_score': random.randint(85, 95),
            'current_consumption': 150 + random.randint(-50, 100)  # Simulated watts
        }

    # Feature 4: Invisible Caregiver Check-in
    def invisible_caregiver_checkin(self):
        """Silent wellness monitoring and alerts"""
        sensor_data = self.sensors.get_comprehensive_sensor_data()

        alerts = []
        alert_level = "Normal"

        # Health monitoring
        if sensor_data['heart_rate'] > 100 or sensor_data['heart_rate'] < 55:
            alerts.append(f"Heart rate: {sensor_data['heart_rate']} BPM - outside normal range")
            alert_level = "Health Concern"

        # Activity monitoring
        if sensor_data['activity_level'] < 3 and datetime.now().hour > 10:
            alerts.append("Low activity level detected")
            if alert_level == "Normal":
                alert_level = "Activity Concern"

        # Extended inactivity
        if not sensor_data['motion_detected']:
            last_motion = self.feature_states.get('last_motion_time', datetime.now())
            inactive_hours = (datetime.now() - last_motion).total_seconds() / 3600

            if inactive_hours > 4 and datetime.now().hour < 22:
                alerts.append(f"No motion detected for {inactive_hours:.1f} hours")
                alert_level = "Wellness Check Required"
        else:
            self.feature_states['last_motion_time'] = datetime.now()

        # Send caregiver notification if needed
        if alert_level != "Normal":
            self._send_caregiver_notification(alert_level, alerts)

        return {
            'alert_level': alert_level,
            'alerts': alerts,
            'last_check': datetime.now(),
            'heart_rate': sensor_data['heart_rate'],
            'activity_level': sensor_data['activity_level'],
            'caregiver_notified': alert_level != "Normal"
        }

    def _send_caregiver_notification(self, level, alerts):
        """Send notification to caregivers"""
        # In real implementation, this would send SMS/email
        notification = {
            'timestamp': datetime.now(),
            'level': level,
            'message': f"NUMA Alert: {level} - {'; '.join(alerts[:2])}"
        }
        self.notifications.append(notification)
        print(f"Caregiver notification sent: {notification['message']}")

    # Feature 5: Micro-Conversations (Anticipation Layer)
    def micro_conversations(self):
        """Context-aware proactive conversations"""
        sensor_data = self.sensors.get_comprehensive_sensor_data()
        conversations = []

        current_time = datetime.now()
        hour = current_time.hour

        # Morning conversation
        if 7 <= hour <= 9 and not self.feature_states.get('morning_greeting_today'):
            conversations.append({
                'trigger': 'morning_routine',
                'message': "Good morning! I've prepared your environment for a great day ahead.",
                'actions': ['optimize_lighting', 'check_temperature'],
                'priority': 'high'
            })
            self.feature_states['morning_greeting_today'] = True
            self.voice.speak_response("Good morning! I've prepared your environment for a great day ahead.")

        # Comfort adjustment conversation
        if sensor_data['comfort_score'] < 6:
            conversations.append({
                'trigger': 'comfort_optimization',
                'message': f"I notice the room might be uncomfortable. Shall I adjust the temperature?",
                'actions': ['adjust_temperature', 'optimize_lighting'],
                'priority': 'medium'
            })

        # Activity encouragement
        if sensor_data['activity_level'] < 3 and hour > 10:
            conversations.append({
                'trigger': 'activity_encouragement',
                'message': "It's been quiet here. Would you like me to play some music or suggest a light activity?",
                'actions': ['play_music', 'suggest_activity'],
                'priority': 'low'
            })

        # Evening routine
        if 20 <= hour <= 22:
            conversations.append({
                'trigger': 'evening_routine',
                'message': "Evening time! I can help you wind down with dimmed lights and a comfortable temperature.",
                'actions': ['dim_lights', 'adjust_temperature'],
                'priority': 'medium'
            })

        return {
            'active_conversations': conversations,
            'conversation_count': len(conversations),
            'last_interaction': current_time
        }

    # Feature 6: Gentle Wake-Up System
    def gentle_wakeup_system(self):
        """Natural wake-up assistance"""
        current_time = datetime.now()
        wake_time = datetime.strptime("07:30", "%H:%M").time()
        current_time_only = current_time.time()

        wake_up_active = False
        phase = "Inactive"

        # Calculate time until wake up
        wake_datetime = datetime.combine(current_time.date(), wake_time)
        if current_time_only > wake_time:
            wake_datetime += timedelta(days=1)

        time_to_wake = (wake_datetime - current_time).total_seconds() / 60  # minutes

        # Wake-up phases
        if 0 <= time_to_wake <= 30:  # 30 minutes before
            phase = "Preparation"
            self.hardware.set_led_brightness(20)  # Very dim start
            wake_up_active = True

        elif 0 <= time_to_wake <= 15:  # 15 minutes before
            phase = "Light Therapy" 
            self.hardware.set_led_brightness(40)  # Gradual increase
            wake_up_active = True

        elif 0 <= time_to_wake <= 5:  # 5 minutes before
            phase = "Gentle Sounds"
            self.hardware.set_led_brightness(60)
            # In real implementation, would play nature sounds
            wake_up_active = True

        elif time_to_wake <= 0:  # Wake time
            phase = "Wake Up"
            self.hardware.set_led_brightness(80)
            self.voice.speak_response("Good morning! I hope you had a restful sleep.")
            wake_up_active = True

        return {
            'wake_up_active': wake_up_active,
            'current_phase': phase,
            'target_wake_time': wake_time.strftime("%H:%M"),
            'minutes_to_wake': max(0, int(time_to_wake)),
            'sleep_quality_estimate': random.uniform(7.0, 9.5)
        }

    # Feature 7: Silent Fall Detection
    def silent_fall_detection(self):
        """Advanced fall detection system"""
        # Simulate accelerometer data
        accel_magnitude = random.uniform(8, 12)  # Normal: 9.8 ± 2

        # Simulate fall event (low probability)
        fall_detected = random.random() < 0.02  # 2% chance for demo

        if fall_detected or self.feature_states.get('demo_fall_trigger', False):
            # Emergency response
            self.hardware.emergency_mode()
            self.voice.speak_response("Fall detected! Emergency services have been contacted. Please stay calm.")

            # Reset demo trigger
            if 'demo_fall_trigger' in self.feature_states:
                del self.feature_states['demo_fall_trigger']

            return {
                'fall_detected': True,
                'confidence': 0.94,
                'location': random.choice(['Living Room', 'Bedroom', 'Kitchen', 'Bathroom']),
                'severity': random.choice(['Minor', 'Moderate', 'Severe']),
                'emergency_contacts_notified': True,
                'response_time': "< 30 seconds",
                'sensor_data': {
                    'acceleration_magnitude': 18.5,  # High acceleration indicating fall
                    'impact_detected': True,
                    'motion_cessation': True
                }
            }
        else:
            return {
                'fall_detected': False,
                'system_status': 'Active Monitoring',
                'sensor_health': 'All sensors operational',
                'last_calibration': datetime.now() - timedelta(hours=2),
                'false_positive_rate': '< 1%',
                'monitoring_duration': '24/7'
            }

    def trigger_fall_demo(self):
        """Trigger fall detection demo"""
        self.feature_states['demo_fall_trigger'] = True

    # Continue with remaining features...
    # Feature 8: Routine Prediction
    def routine_prediction(self):
        """AI-powered routine learning and prediction"""
        current_time = datetime.now()
        hour = current_time.hour

        # Simulate learned patterns
        predicted_activities = []

        if hour == 8:
            predicted_activities.append({
                'activity': 'Morning tea/coffee',
                'probability': 0.89,
                'expected_time': '08:15',
                'preparation': 'I can prepare warm water if needed'
            })

        elif hour == 13:
            predicted_activities.append({
                'activity': 'Lunch time',
                'probability': 0.82,
                'expected_time': '13:30', 
                'preparation': 'Adjusting lighting for dining'
            })

        elif hour == 19:
            predicted_activities.append({
                'activity': 'Evening relaxation',
                'probability': 0.91,
                'expected_time': '19:15',
                'preparation': 'Dimming lights, comfortable temperature'
            })

        elif hour == 21:
            predicted_activities.append({
                'activity': 'Bedtime preparation',
                'probability': 0.85,
                'expected_time': '21:45',
                'preparation': 'Gradual lighting reduction'
            })

        # Proactively prepare for predicted activities
        for activity in predicted_activities:
            if activity['probability'] > 0.8:
                self._prepare_for_activity(activity)

        return {
            'predictions': predicted_activities,
            'learning_confidence': 0.87,
            'days_of_learning': random.randint(15, 30),
            'pattern_stability': 0.92
        }

    def _prepare_for_activity(self, activity):
        """Prepare environment for predicted activity"""
        if 'tea' in activity['activity'].lower():
            self.hardware.control_pump(True, duration=1)  # Pre-warm water system
        elif 'relaxation' in activity['activity'].lower():
            self.hardware.set_led_brightness(40)  # Dim lighting
        elif 'bedtime' in activity['activity'].lower():
            self.hardware.set_led_brightness(20)  # Very dim

    # Feature 9: Voice + Contextual Proactivity
    def voice_contextual_proactivity(self):
        """Process voice commands with context"""
        latest_command = self.voice.get_latest_command()

        if latest_command:
            command_text = latest_command['command']
            response = self._process_contextual_command(command_text)

            self.voice.speak_response(response['message'])

            # Execute actions
            for action in response['actions']:
                self._execute_voice_action(action)

            return {
                'command_received': command_text,
                'response_given': response['message'],
                'actions_executed': response['actions'],
                'context_factors': response['context'],
                'timestamp': latest_command['timestamp']
            }

        return {
            'status': 'Listening',
            'last_command': self.feature_states.get('last_voice_command', 'None'),
            'recognition_active': self.voice.is_listening
        }

    def _process_contextual_command(self, command):
        """Process command with environmental context"""
        sensor_data = self.sensors.get_comprehensive_sensor_data()

        if any(word in command for word in ['cold', 'chilly', 'freezing']):
            return {
                'message': f"I understand you're feeling cold. The temperature is {sensor_data['temperature']}°C. I'm warming up the room for you.",
                'actions': ['increase_temperature', 'reduce_fan'],
                'context': {'temperature': sensor_data['temperature'], 'comfort_score': sensor_data['comfort_score']}
            }

        elif any(word in command for word in ['hot', 'warm', 'stuffy']):
            return {
                'message': f"Let me cool things down. I'm increasing the fan and optimizing airflow.",
                'actions': ['increase_fan', 'improve_circulation'],
                'context': {'temperature': sensor_data['temperature']}
            }

        elif any(word in command for word in ['tired', 'sleepy', 'rest']):
            return {
                'message': "I'll prepare a comfortable environment for your rest. Dimming lights and reducing noise.",
                'actions': ['dim_lights', 'reduce_activity'],
                'context': {'activity_level': sensor_data['activity_level']}
            }

        elif any(word in command for word in ['help', 'assistance']):
            return {
                'message': "I'm here to help! What do you need assistance with?",
                'actions': ['standby_assistance'],
                'context': {'general_help': True}
            }

        elif any(word in command for word in ['water', 'thirsty', 'drink']):
            return {
                'message': "Of course! I'm preparing fresh water for you right away.",
                'actions': ['activate_water', 'hydration_reminder'],
                'context': {'hydration_needed': True}
            }

        else:
            return {
                'message': "I understand. How can I make you more comfortable?",
                'actions': ['general_comfort'],
                'context': {'general_request': True}
            }

    def _execute_voice_action(self, action):
        """Execute actions based on voice commands"""
        if action == 'increase_temperature':
            self.hardware.set_fan_speed(max(0, self.hardware.device_states['fan_speed'] - 20))
        elif action == 'reduce_fan':
            self.hardware.set_fan_speed(max(0, self.hardware.device_states['fan_speed'] - 30))
        elif action == 'increase_fan':
            self.hardware.set_fan_speed(min(100, self.hardware.device_states['fan_speed'] + 40))
        elif action == 'dim_lights':
            self.hardware.set_led_brightness(20)
        elif action == 'activate_water':
            self.hardware.control_pump(True, duration=3)

# Initialize NUMA system
@st.cache_resource
def initialize_numa_system():
    """Initialize complete NUMA system"""
    hardware = RaspberryPiController()
    voice = USBVoiceRecognition()
    sensors = AdvancedSensorSimulator()
    features = NUMAFeatures(hardware, voice, sensors)

    # Start voice recognition
    voice.start_listening()

    return {
        'hardware': hardware,
        'voice': voice, 
        'sensors': sensors,
        'features': features
    }

def main():
    load_professional_css()

    # Initialize NUMA system
    if 'numa_system' not in st.session_state:
        st.session_state.numa_system = initialize_numa_system()

    numa = st.session_state.numa_system

    # Header
    st.markdown('<h1 class="numa-main-title">NUMA</h1>', unsafe_allow_html=True)
    st.markdown('<p class="numa-subtitle">Technology that feels like family - IIT Guwahati Hackathon Demo</p>', unsafe_allow_html=True)

    # Sidebar controls
    with st.sidebar:
        st.markdown("## 🎛️ NUMA Demo Controls")

        # System status
        st.markdown("### System Status")

        # Voice recognition status
        voice_status = "🟢 Active" if numa['voice'].is_listening else "🔴 Inactive"
        st.markdown(f"**USB Microphone:** {voice_status}")

        # Hardware status
        pi_status = "🟢 Connected" if numa['hardware'].pi_available else "🟡 Simulation"
        st.markdown(f"**Raspberry Pi 5:** {pi_status}")

        st.markdown("---")

        # Demo triggers
        st.markdown("### 🎭 Demo Triggers")

        if st.button("🚨 Trigger Fall Detection Demo", type="primary"):
            numa['features'].trigger_fall_demo()
            st.success("Fall detection demo triggered!")

        if st.button("💧 Trigger Hydration Reminder"):
            numa['features'].feature_states['last_hydration'] = datetime.now() - timedelta(hours=3)
            st.success("Hydration reminder will trigger!")

        if st.button("🌡️ Simulate High Temperature"):
            # This would normally come from sensors
            st.success("Temperature simulation updated!")

        st.markdown("---")

        # Hardware controls
        st.markdown("### ⚙️ Direct Hardware Control")

        fan_speed = st.slider("🌀 Fan Speed", 0, 100, numa['hardware'].device_states['fan_speed'])
        if fan_speed != numa['hardware'].device_states['fan_speed']:
            numa['hardware'].set_fan_speed(fan_speed)

        led_brightness = st.slider("💡 LED Brightness", 0, 100, numa['hardware'].device_states['led_brightness'])
        if led_brightness != numa['hardware'].device_states['led_brightness']:
            numa['hardware'].set_led_brightness(led_brightness)

        if st.button("💧 Activate Water Pump"):
            numa['hardware'].control_pump(True, duration=3)
            st.success("Water pump activated!")

    # Main feature tabs
    st.markdown("## 🌟 NUMA Features Demonstration")

    # Create tabs for all 13 features
    tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8, tab9, tab10, tab11, tab12, tab13 = st.tabs([
        "1️⃣ Emotional Awareness",
        "2️⃣ Wellness Reminders", 
        "3️⃣ Energy Saver",
        "4️⃣ Caregiver Check-in",
        "5️⃣ Micro-Conversations",
        "6️⃣ Gentle Wake-Up",
        "7️⃣ Fall Detection", 
        "8️⃣ Routine Prediction",
        "9️⃣ Voice Proactivity",
        "🔟 Safety Guardian",
        "1️⃣1️⃣ Energy Optimization",
        "1️⃣2️⃣ Zero-Learning UI",
        "1️⃣3️⃣ Caregiver Link"
    ])

    with tab1:
        display_emotional_awareness(numa)

    with tab2:
        display_wellness_reminders(numa)

    with tab3:
        display_energy_saver(numa)

    with tab4:
        display_caregiver_checkin(numa)

    with tab5:
        display_micro_conversations(numa)

    with tab6:
        display_gentle_wakeup(numa)

    with tab7:
        display_fall_detection(numa)

    with tab8:
        display_routine_prediction(numa)

    with tab9:
        display_voice_proactivity(numa)

    with tab10:
        display_safety_guardian(numa)

    with tab11:
        display_energy_optimization(numa)

    with tab12:
        display_zero_learning_ui(numa)

    with tab13:
        display_caregiver_link(numa)

def display_emotional_awareness(numa):
    """Feature 1: Ambient Emotional Awareness"""
    st.markdown("""
    <div class="feature-section">
        <div class="feature-header">
            <div class="feature-number">1</div>
            <span>Ambient Emotional Awareness (Mood Lighting)</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Get feature data
    emotional_data = numa['features'].ambient_emotional_awareness()

    col1, col2 = st.columns([2, 1])

    with col1:
        # Mood visualization
        fig = create_mood_lighting_chart(emotional_data)
        st.plotly_chart(fig, use_container_width=True)

        # Status
        st.markdown(f"""
        <div class="status-badge status-{'active' if emotional_data['comfort_score'] >= 7 else 'warning' if emotional_data['comfort_score'] >= 5 else 'critical'}">
            🎭 Current Mood: {emotional_data['mood']}
        </div>
        """, unsafe_allow_html=True)

    with col2:
        # Metrics
        st.markdown(f"""
        <div class="metric-box">
            <div class="metric-value">{emotional_data['comfort_score']}/10</div>
            <div class="metric-label">Comfort Score</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"**LED Brightness:** {emotional_data['brightness']}%")
        st.markdown(f"**Lighting Color:** {emotional_data['mood']}")

    # Environmental factors
    st.markdown("### 🌡️ Environmental Factors")

    factors_cols = st.columns(4)
    factors = emotional_data['factors']

    with factors_cols[0]:
        st.metric("Temperature", f"{factors['temperature']}°C")
    with factors_cols[1]:
        st.metric("Humidity", f"{factors['humidity']}%") 
    with factors_cols[2]:
        st.metric("Air Quality", f"{factors['air_quality']}/100")
    with factors_cols[3]:
        st.metric("Light Level", f"{factors['light_level']} lux")

def display_wellness_reminders(numa):
    """Feature 2: Wellness/Hydration & Health Reminders"""
    st.markdown("""
    <div class="feature-section">
        <div class="feature-header">
            <div class="feature-number">2</div>
            <span>Wellness / Hydration & Health Reminders</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    wellness_data = numa['features'].wellness_hydration_reminders()

    col1, col2 = st.columns(2)

    with col1:
        # Hydration gauge
        fig = create_hydration_gauge(wellness_data['hydration_percentage'])
        st.plotly_chart(fig, use_container_width=True)

        if wellness_data['reminder_triggered']:
            st.markdown("""
            <div class="demo-area demo-active pulse-animation">
                💧 HYDRATION REMINDER ACTIVATED!<br>
                Water pump dispensing... Voice reminder playing...
            </div>
            """, unsafe_allow_html=True)

    with col2:
        st.markdown("### 📊 Daily Progress")

        st.markdown(f"""
        <div class="metric-box">
            <div class="metric-value">{wellness_data['daily_intake']}/8</div>
            <div class="metric-label">Glasses Today</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"**Hours since last drink:** {wellness_data['hours_since_last']}")
        st.markdown(f"**Next reminder:** {wellness_data['next_reminder'].strftime('%H:%M')}")

        # Progress bar
        progress = wellness_data['hydration_percentage'] / 100
        st.progress(progress, text=f"Daily Hydration: {wellness_data['hydration_percentage']:.0f}%")

def display_energy_saver(numa):
    """Feature 3: Proactive Energy Saver"""
    st.markdown("""
    <div class="feature-section">
        <div class="feature-header">
            <div class="feature-number">3</div>
            <span>Proactive Energy Saver</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    energy_data = numa['features'].proactive_energy_saver()

    col1, col2 = st.columns([2, 1])

    with col1:
        # Energy consumption chart
        fig = create_energy_consumption_chart(energy_data)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("### ⚡ Savings Summary")

        st.markdown(f"""
        <div class="metric-box">
            <div class="metric-value">₹{energy_data['daily_savings_inr']}</div>
            <div class="metric-label">Daily Savings</div>
        </div>
        """, unsafe_allow_html=True)

        st.metric("Power Saved", f"{energy_data['estimated_savings_watts']}W")
        st.metric("Efficiency Score", f"{energy_data['efficiency_score']}%")

    # Actions taken
    if energy_data['actions_taken']:
        st.markdown("### 🤖 Proactive Actions")
        for action in energy_data['actions_taken']:
            st.markdown(f"✅ {action}")
    else:
        st.info("🌟 All systems optimized - no actions needed!")

def display_caregiver_checkin(numa):
    """Feature 4: Invisible Caregiver Check-in"""
    st.markdown("""
    <div class="feature-section">
        <div class="feature-header">
            <div class="feature-number">4</div>
            <span>Invisible Check-in for Caregivers</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    checkin_data = numa['features'].invisible_caregiver_checkin()

    # Alert status
    status_colors = {
        'Normal': 'status-active',
        'Activity Concern': 'status-warning', 
        'Health Concern': 'status-warning',
        'Wellness Check Required': 'status-critical'
    }

    st.markdown(f"""
    <div class="status-badge {status_colors.get(checkin_data['alert_level'], 'status-info')}">
        🛡️ Status: {checkin_data['alert_level']}
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        # Vital signs
        st.markdown("### 💓 Health Monitoring")

        vital_cols = st.columns(2)
        with vital_cols[0]:
            st.metric("Heart Rate", f"{checkin_data['heart_rate']} BPM")
        with vital_cols[1]:
            st.metric("Activity Level", f"{checkin_data['activity_level']}/10")

        # Health trend chart
        fig = create_health_trend_chart(checkin_data)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("### 📱 Caregiver Notifications")

        if checkin_data['alerts']:
            for alert in checkin_data['alerts']:
                st.warning(f"⚠️ {alert}")
        else:
            st.success("✅ All wellness indicators normal")

        if checkin_data['caregiver_notified']:
            st.markdown("""
            <div class="demo-area demo-active">
                📤 CAREGIVER NOTIFIED<br>
                SMS and email alerts sent
            </div>
            """, unsafe_allow_html=True)

def display_micro_conversations(numa):
    """Feature 5: Micro-Conversations (Anticipation Layer)"""
    st.markdown("""
    <div class="feature-section">
        <div class="feature-header">
            <div class="feature-number">5</div>
            <span>Micro-Conversations (Anticipation Layer)</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    conversation_data = numa['features'].micro_conversations()

    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown("### 💬 Active Conversations")

        if conversation_data['active_conversations']:
            for conv in conversation_data['active_conversations']:
                priority_colors = {
                    'high': '#ef4444',
                    'medium': '#f59e0b', 
                    'low': '#6b7280'
                }
                color = priority_colors.get(conv['priority'], '#3b82f6')

                st.markdown(f"""
                <div class="feature-section" style="border-left: 4px solid {color}; margin: 1rem 0;">
                    <strong>🤖 NUMA:</strong> {conv['message']}<br>
                    <small style="color: #6b7280;">Trigger: {conv['trigger']} | Priority: {conv['priority']}</small>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("🌟 All systems comfortable - no conversations needed right now")

    with col2:
        st.markdown("### 📊 Conversation Analytics")

        st.metric("Active Conversations", conversation_data['conversation_count'])
        st.metric("Last Interaction", conversation_data['last_interaction'].strftime('%H:%M'))

        # Conversation types pie chart
        fig = create_conversation_types_chart()
        st.plotly_chart(fig, use_container_width=True)

def display_gentle_wakeup(numa):
    """Feature 6: Gentle Wake-Up System"""
    st.markdown("""
    <div class="feature-section">
        <div class="feature-header">
            <div class="feature-number">6</div>
            <span>Gentle Wake-Up System</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    wakeup_data = numa['features'].gentle_wakeup_system()

    col1, col2 = st.columns(2)

    with col1:
        # Wake-up timeline
        st.markdown("### 🌅 Wake-Up Timeline")

        fig = create_wakeup_timeline(wakeup_data)
        st.plotly_chart(fig, use_container_width=True)

        if wakeup_data['wake_up_active']:
            st.markdown(f"""
            <div class="demo-area demo-active breathing-animation">
                🌅 WAKE-UP ACTIVE<br>
                Phase: {wakeup_data['current_phase']}<br>
                Gradual lighting in progress...
            </div>
            """, unsafe_allow_html=True)

    with col2:
        st.markdown("### ⏰ Sleep Information")

        st.metric("Target Wake Time", wakeup_data['target_wake_time'])
        st.metric("Minutes to Wake", wakeup_data['minutes_to_wake'])
        st.metric("Sleep Quality", f"{wakeup_data['sleep_quality_estimate']:.1f}/10")

        st.markdown(f"**Current Phase:** {wakeup_data['current_phase']}")

        # Wake-up phases
        phases = ["Inactive", "Preparation", "Light Therapy", "Gentle Sounds", "Wake Up"]
        current_phase_index = phases.index(wakeup_data['current_phase']) if wakeup_data['current_phase'] in phases else 0

        for i, phase in enumerate(phases):
            if i <= current_phase_index:
                st.markdown(f"✅ {phase}")
            else:
                st.markdown(f"⏳ {phase}")

def display_fall_detection(numa):
    """Feature 7: Silent Fall Detection"""
    st.markdown("""
    <div class="feature-section">
        <div class="feature-header">
            <div class="feature-number">7</div>
            <span>Silent Fall Detection (Simulated Demo)</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    fall_data = numa['features'].silent_fall_detection()

    if fall_data['fall_detected']:
        # Emergency display
        st.markdown(f"""
        <div class="emergency-alert">
            🚨 FALL DETECTED - EMERGENCY RESPONSE ACTIVATED!<br>
            Location: {fall_data['location']} | Severity: {fall_data['severity']}<br>
            Confidence: {fall_data['confidence']:.1%} | Response Time: {fall_data['response_time']}
        </div>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### 🚨 Emergency Actions")
            st.markdown("✅ LED emergency flashing activated")
            st.markdown("✅ Buzzer alarm sounding")
            st.markdown("✅ Emergency services contacted")
            st.markdown("✅ Family members notified")

        with col2:
            st.markdown("### 📊 Sensor Data")
            sensor_data = fall_data['sensor_data']
            st.metric("Acceleration", f"{sensor_data['acceleration_magnitude']:.1f} m/s²")
            st.metric("Impact Detected", "Yes" if sensor_data['impact_detected'] else "No")
            st.metric("Motion Status", "Stopped" if sensor_data['motion_cessation'] else "Active")
    else:
        # Normal monitoring display
        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### 🛡️ Monitoring Status")

            st.markdown(f"""
            <div class="status-badge status-active">
                ✅ {fall_data['system_status']}
            </div>
            """, unsafe_allow_html=True)

            st.metric("Sensor Health", fall_data['sensor_health'])
            st.metric("False Positive Rate", fall_data['false_positive_rate'])
            st.metric("Monitoring Duration", fall_data['monitoring_duration'])

        with col2:
            # Fall detection sensitivity chart
            fig = create_fall_detection_chart()
            st.plotly_chart(fig, use_container_width=True)

    # Demo trigger button
    if st.button("🎭 Trigger Fall Detection Demo", key="fall_demo"):
        numa['features'].trigger_fall_demo()
        st.rerun()

def display_routine_prediction(numa):
    """Feature 8: Routine Prediction (Tiny AI twist)"""
    st.markdown("""
    <div class="feature-section">
        <div class="feature-header">
            <div class="feature-number">8</div>
            <span>Routine Prediction (Tiny AI twist)</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    routine_data = numa['features'].routine_prediction()

    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown("### 🔮 Predicted Activities")

        if routine_data['predictions']:
            for prediction in routine_data['predictions']:
                confidence_color = "#10b981" if prediction['probability'] > 0.8 else "#f59e0b" if prediction['probability'] > 0.6 else "#6b7280"

                st.markdown(f"""
                <div class="feature-section" style="border-left: 4px solid {confidence_color};">
                    <strong>{prediction['activity']}</strong><br>
                    Expected: {prediction['expected_time']} | Confidence: {prediction['probability']:.0%}<br>
                    <em>Preparation: {prediction['preparation']}</em>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("🤖 AI is learning your routines - check back soon!")

    with col2:
        st.markdown("### 🧠 AI Learning Stats")

        st.metric("Learning Confidence", f"{routine_data['learning_confidence']:.0%}")
        st.metric("Days of Learning", routine_data['days_of_learning'])
        st.metric("Pattern Stability", f"{routine_data['pattern_stability']:.0%}")

        # Learning progress chart
        fig = create_learning_progress_chart(routine_data)
        st.plotly_chart(fig, use_container_width=True)

def display_voice_proactivity(numa):
    """Feature 9: Voice + Contextual Proactivity"""
    st.markdown("""
    <div class="feature-section">
        <div class="feature-header">
            <div class="feature-number">9</div>
            <span>Voice + Contextual Proactivity</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    voice_data = numa['features'].voice_contextual_proactivity()

    col1, col2 = st.columns([2, 1])

    with col1:
        # Voice visualization
        st.markdown("### 🎤 Voice Interface")

        # Voice wave animation
        st.markdown("""
        <div class="voice-visual">
            <div class="voice-bar"></div>
            <div class="voice-bar"></div>
            <div class="voice-bar"></div>
            <div class="voice-bar"></div>
            <div class="voice-bar"></div>
        </div>
        <p style="text-align: center; color: #6b7280;">Listening for commands...</p>
        """, unsafe_allow_html=True)

        # Recent command display
        if 'command_received' in voice_data:
            st.markdown(f"""
            <div class="feature-section" style="background: rgba(59, 130, 246, 0.1);">
                <strong>👤 You:</strong> "{voice_data['command_received']}"<br>
                <strong>🤖 NUMA:</strong> {voice_data['response_given']}<br>
                <small>Actions: {', '.join(voice_data['actions_executed'])}</small>
            </div>
            """, unsafe_allow_html=True)

        # Voice command examples
        st.markdown("### 🗣️ Try These Commands:")
        commands = [
            "Hey NUMA, I'm feeling cold",
            "NUMA, I'm tired and want to rest", 
            "I need some water please",
            "Help me, I need assistance",
            "It's too hot in here"
        ]

        for cmd in commands:
            st.markdown(f"💬 *{cmd}*")

    with col2:
        st.markdown("### 📊 Voice Analytics")

        st.markdown(f"""
        <div class="status-badge {'status-active' if voice_data.get('recognition_active') else 'status-warning'}">
            🎤 Recognition: {'Active' if voice_data.get('recognition_active') else 'Inactive'}
        </div>
        """, unsafe_allow_html=True)

        st.metric("Last Command", voice_data.get('last_command', 'None'))

        # Command types chart
        fig = create_voice_command_chart()
        st.plotly_chart(fig, use_container_width=True)

def display_safety_guardian(numa):
    """Feature 10: Safety Guardian Mode"""
    st.markdown("""
    <div class="feature-section">
        <div class="feature-header">
            <div class="feature-number">10</div>
            <span>Safety Guardian Mode</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Combine safety features
    safety_status = "Active"
    monitors = [
        {"name": "Fall Detection", "status": "Active", "confidence": 0.98},
        {"name": "Health Monitoring", "status": "Normal", "confidence": 0.94},
        {"name": "Environmental Safety", "status": "Safe", "confidence": 0.92},
        {"name": "Activity Tracking", "status": "Normal", "confidence": 0.89},
        {"name": "Sound Analysis", "status": "Listening", "confidence": 0.87}
    ]

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🛡️ Active Safety Monitors")

        for monitor in monitors:
            status_color = "status-active" if monitor['status'] in ['Active', 'Normal', 'Safe', 'Listening'] else "status-warning"

            st.markdown(f"""
            <div class="feature-section" style="margin: 0.5rem 0;">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <strong>{monitor['name']}</strong>
                    <div class="status-badge {status_color}">
                        {monitor['status']}
                    </div>
                </div>
                <small>Confidence: {monitor['confidence']:.0%}</small>
            </div>
            """, unsafe_allow_html=True)

    with col2:
        st.markdown("### 📊 Safety Dashboard")

        # Overall safety score
        overall_safety = sum(m['confidence'] for m in monitors) / len(monitors)

        st.markdown(f"""
        <div class="metric-box">
            <div class="metric-value">{overall_safety:.0%}</div>
            <div class="metric-label">Overall Safety Score</div>
        </div>
        """, unsafe_allow_html=True)

        # Safety monitoring chart
        fig = create_safety_monitoring_chart(monitors)
        st.plotly_chart(fig, use_container_width=True)

def display_energy_optimization(numa):
    """Feature 11: Energy Optimization Demo"""
    st.markdown("""
    <div class="feature-section">
        <div class="feature-header">
            <div class="feature-number">11</div>
            <span>Energy Optimization Dashboard</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Real-time energy data
    devices = {
        'Fan': {'power': numa['hardware'].device_states['fan_speed'] * 0.5, 'status': 'ON' if numa['hardware'].device_states['fan_speed'] > 0 else 'OFF'},
        'LED Lights': {'power': numa['hardware'].device_states['led_brightness'] * 0.3, 'status': 'ON' if numa['hardware'].device_states['led_brightness'] > 0 else 'OFF'},
        'Water Pump': {'power': 15 if numa['hardware'].device_states['pump_active'] else 0, 'status': 'ON' if numa['hardware'].device_states['pump_active'] else 'OFF'},
        'NUMA System': {'power': 8, 'status': 'ON'}
    }

    total_power = sum(device['power'] for device in devices.values())

    col1, col2 = st.columns([2, 1])

    with col1:
        # Real-time power consumption
        fig = create_realtime_power_chart(devices)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("### ⚡ Power Metrics")

        st.metric("Total Power", f"{total_power:.1f} W")
        st.metric("Daily Cost", f"₹{total_power * 24 * 0.008:.2f}")
        st.metric("Monthly Est.", f"₹{total_power * 24 * 30 * 0.008:.0f}")

    # Device status table
    st.markdown("### 🔌 Device Status")

    device_data = []
    for name, data in devices.items():
        device_data.append({
            'Device': name,
            'Power (W)': f"{data['power']:.1f}",
            'Status': data['status'],
            'Daily Cost (₹)': f"{data['power'] * 24 * 0.008:.2f}"
        })

    df = pd.DataFrame(device_data)
    st.dataframe(df, use_container_width=True, hide_index=True)

def display_zero_learning_ui(numa):
    """Feature 12: Zero-Learning UI"""
    st.markdown("""
    <div class="feature-section">
        <div class="feature-header">
            <div class="feature-number">12</div>
            <span>Zero-Learning UI</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### ✨ Interface Design Principles")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        #### 🎨 Visual Communication
        - **LED Colors:**
          - 🟢 Green: All good, hydration reminder
          - 🔵 Blue: Comfortable, normal operation  
          - 🟡 Yellow: Attention needed, adjusting
          - 🔴 Red: Emergency, fall detected

        #### 🎤 Voice Interface
        - **No wake words required** - always listening
        - **Natural language** - speak normally
        - **Context awareness** - understands your needs
        - **Gentle responses** - caring, not robotic
        """)

    with col2:
        st.markdown("""
        #### 📱 Zero Learning Features
        - **No apps to download** - works immediately
        - **No screens to learn** - pure ambient interface
        - **No buttons to press** - voice and automatic
        - **No setup required** - learns your patterns

        #### 🏠 Invisible Operation
        - **Proactive actions** - works before you ask
        - **Silent monitoring** - non-intrusive presence
        - **Gradual adaptation** - learns without teaching
        - **Family-like care** - intuitive understanding
        """)

    # UI demonstration
    st.markdown("### 🎭 Interface Demonstration")

    ui_demo_cols = st.columns(4)

    with ui_demo_cols[0]:
        st.markdown("""
        <div class="demo-area" style="background: rgba(16, 185, 129, 0.2);">
            🟢<br><strong>Hydration</strong><br>Gentle green pulse
        </div>
        """, unsafe_allow_html=True)

    with ui_demo_cols[1]:
        st.markdown("""
        <div class="demo-area" style="background: rgba(59, 130, 246, 0.2);">
            🔵<br><strong>Comfort</strong><br>Steady blue glow
        </div>
        """, unsafe_allow_html=True)

    with ui_demo_cols[2]:
        st.markdown("""
        <div class="demo-area" style="background: rgba(245, 158, 11, 0.2);">
            🟡<br><strong>Attention</strong><br>Slow yellow pulse
        </div>
        """, unsafe_allow_html=True)

    with ui_demo_cols[3]:
        st.markdown("""
        <div class="demo-area" style="background: rgba(239, 68, 68, 0.2);">
            🔴<br><strong>Emergency</strong><br>Fast red flash
        </div>
        """, unsafe_allow_html=True)

def display_caregiver_link(numa):
    """Feature 13: Caregiver Link"""
    st.markdown("""
    <div class="feature-section">
        <div class="feature-header">
            <div class="feature-number">13</div>
            <span>Caregiver Link</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Simulated caregiver dashboard
    st.markdown("### 👨‍⚕️ Remote Caregiver Dashboard")

    # Status overview
    status_cols = st.columns(4)

    with status_cols[0]:
        st.markdown(f"""
        <div class="metric-box">
            <div class="metric-value">Normal</div>
            <div class="metric-label">Overall Status</div>
        </div>
        """, unsafe_allow_html=True)

    with status_cols[1]:
        sensor_data = numa['sensors'].get_comprehensive_sensor_data()
        st.markdown(f"""
        <div class="metric-box">
            <div class="metric-value">{sensor_data['heart_rate']}</div>
            <div class="metric-label">Heart Rate (BPM)</div>
        </div>
        """, unsafe_allow_html=True)

    with status_cols[2]:
        st.markdown(f"""
        <div class="metric-box">
            <div class="metric-value">{sensor_data['activity_level']}/10</div>
            <div class="metric-label">Activity Level</div>
        </div>
        """, unsafe_allow_html=True)

    with status_cols[3]:
        st.markdown(f"""
        <div class="metric-box">
            <div class="metric-value">{sensor_data['comfort_score']:.1f}/10</div>
            <div class="metric-label">Comfort Score</div>
        </div>
        """, unsafe_allow_html=True)

    # Dashboard sections
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 📊 Weekly Health Trends")

        # Simulated weekly data
        fig = create_weekly_health_trends()
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("### 📱 Recent Notifications")

        notifications = [
            {"time": "14:30", "type": "info", "message": "Daily hydration goal achieved"},
            {"time": "12:15", "type": "success", "message": "Good activity levels maintained"},  
            {"time": "09:30", "type": "info", "message": "Morning routine completed normally"},
            {"time": "08:45", "type": "success", "message": "Gentle wake-up cycle completed"}
        ]

        for notif in notifications:
            icon = "ℹ️" if notif['type'] == 'info' else "✅"
            st.markdown(f"""
            <div style="padding: 0.5rem; margin: 0.25rem 0; background: rgba(59, 130, 246, 0.1); border-radius: 8px;">
                {icon} <strong>{notif['time']}</strong> - {notif['message']}
            </div>
            """, unsafe_allow_html=True)

    # Emergency contacts
    st.markdown("### 🚨 Emergency Contacts")

    contacts = [
        {"name": "Primary Caregiver", "phone": "+91-98765-43210", "relation": "Daughter"},
        {"name": "Family Doctor", "phone": "+91-98765-43211", "relation": "Dr. Sharma"},
        {"name": "Emergency Services", "phone": "108", "relation": "Ambulance"}
    ]

    contact_cols = st.columns(len(contacts))

    for i, contact in enumerate(contacts):
        with contact_cols[i]:
            st.markdown(f"""
            <div class="feature-section" style="text-align: center;">
                <strong>{contact['name']}</strong><br>
                {contact['phone']}<br>
                <small>{contact['relation']}</small>
            </div>
            """, unsafe_allow_html=True)

# Chart creation functions
def create_mood_lighting_chart(emotional_data):
    """Create mood lighting visualization"""
    fig = go.Figure()

    # Create ambient light effect
    x_positions = list(range(5))
    y_positions = [0] * 5
    sizes = [60, 80, 120, 80, 60]

    fig.add_trace(go.Scatter(
        x=x_positions,
        y=y_positions,
        mode='markers',
        marker=dict(
            size=sizes,
            color=emotional_data['color'],
            opacity=[0.3, 0.5, 0.9, 0.5, 0.3]
        ),
        showlegend=False,
        hovertemplate=f"Mood: {emotional_data['mood']}<br>Comfort Score: {emotional_data['comfort_score']}/10<extra></extra>"
    ))

    fig.update_layout(
        title=f"Current Mood: {emotional_data['mood']}",
        xaxis=dict(showgrid=False, showticklabels=False, range=[-0.5, 4.5]),
        yaxis=dict(showgrid=False, showticklabels=False, range=[-1, 1]),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        height=300
    )

    return fig

def create_hydration_gauge(percentage):
    """Create hydration level gauge"""
    fig = go.Figure(go.Indicator(
        mode = "gauge+number+delta",
        value = percentage,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': "Daily Hydration Level"},
        delta = {'reference': 100},
        gauge = {
            'axis': {'range': [None, 100]},
            'bar': {'color': "lightblue"},
            'steps': [
                {'range': [0, 50], 'color': "lightgray"},
                {'range': [50, 80], 'color': "yellow"},
                {'range': [80, 100], 'color': "lightgreen"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 90
            }
        }
    ))

    fig.update_layout(height=300)
    return fig

def create_energy_consumption_chart(energy_data):
    """Create energy consumption visualization"""
    devices = ['HVAC', 'Lighting', 'Electronics', 'Appliances']
    consumption = [1.8, 0.3, 0.2, 0.1]
    colors = ['#ef4444', '#f59e0b', '#3b82f6', '#10b981']

    fig = go.Figure(data=[
        go.Bar(
            x=devices,
            y=consumption,
            marker_color=colors,
            text=[f'{c:.1f}W' for c in consumption],
            textposition='auto'
        )
    ])

    fig.update_layout(
        title="Real-time Energy Consumption",
        xaxis_title="Devices",
        yaxis_title="Power (kW)",
        height=300
    )

    return fig

def create_health_trend_chart(checkin_data):
    """Create health trend visualization"""
    hours = list(range(24))
    heart_rates = [65 + 10 * math.sin(h/4) + random.uniform(-5, 5) for h in hours]

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=hours,
        y=heart_rates,
        mode='lines+markers',
        name='Heart Rate',
        line=dict(color='#ef4444', width=2)
    ))

    # Add normal range
    fig.add_hline(y=100, line_dash="dash", line_color="orange", annotation_text="Upper Normal")
    fig.add_hline(y=60, line_dash="dash", line_color="orange", annotation_text="Lower Normal")

    fig.update_layout(
        title="24-Hour Heart Rate Trend",
        xaxis_title="Hour",
        yaxis_title="Heart Rate (BPM)",
        height=300
    )

    return fig

def create_conversation_types_chart():
    """Create conversation types pie chart"""
    labels = ['Comfort', 'Health', 'Activity', 'Routine']
    values = [30, 25, 25, 20]
    colors = ['#3b82f6', '#ef4444', '#10b981', '#f59e0b']

    fig = go.Figure(data=[go.Pie(labels=labels, values=values, marker_colors=colors)])
    fig.update_layout(title="Conversation Types", height=300)

    return fig

def create_wakeup_timeline(wakeup_data):
    """Create wake-up timeline chart"""
    phases = ['Inactive', 'Preparation', 'Light Therapy', 'Gentle Sounds', 'Wake Up']
    times = [-60, -30, -15, -5, 0]
    current_phase = wakeup_data['current_phase']

    colors = ['lightgray' if phase != current_phase else '#10b981' for phase in phases]

    fig = go.Figure(data=[
        go.Bar(x=phases, y=[100]*5, marker_color=colors)
    ])

    fig.update_layout(
        title="Wake-Up Phase Timeline",
        xaxis_title="Phase",
        yaxis_title="Progress",
        height=300
    )

    return fig

def create_fall_detection_chart():
    """Create fall detection sensitivity chart"""
    time_data = list(range(24))
    sensitivity = [90 + random.uniform(-5, 5) for _ in time_data]

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=time_data,
        y=sensitivity,
        mode='lines+markers',
        name='Detection Sensitivity',
        line=dict(color='#10b981', width=3)
    ))

    fig.update_layout(
        title="Fall Detection Sensitivity (24h)",
        xaxis_title="Hour",
        yaxis_title="Sensitivity (%)",
        height=300
    )

    return fig

def create_learning_progress_chart(routine_data):
    """Create AI learning progress chart"""
    days = list(range(1, 31))
    confidence = [min(95, 20 + day * 2.5 + random.uniform(-5, 5)) for day in days]

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=days,
        y=confidence,
        mode='lines+markers',
        name='Learning Confidence',
        line=dict(color='#8b5cf6', width=3)
    ))

    fig.update_layout(
        title="AI Learning Progress",
        xaxis_title="Days",
        yaxis_title="Confidence (%)",
        height=300
    )

    return fig

def create_voice_command_chart():
    """Create voice command types chart"""
    commands = ['Comfort', 'Help', 'Control', 'Health', 'Other']
    counts = [12, 8, 15, 6, 4]

    fig = go.Figure(data=[
        go.Bar(x=commands, y=counts, marker_color=['#3b82f6', '#ef4444', '#10b981', '#f59e0b', '#8b5cf6'])
    ])

    fig.update_layout(
        title="Voice Command Types",
        xaxis_title="Command Type",
        yaxis_title="Count",
        height=300
    )

    return fig

def create_safety_monitoring_chart(monitors):
    """Create safety monitoring radar chart"""
    categories = [m['name'] for m in monitors]
    values = [m['confidence'] * 100 for m in monitors]

    fig = go.Figure()

    fig.add_trace(go.Scatterpolar(
        r=values,
        theta=categories,
        fill='toself',
        name='Safety Monitoring'
    ))

    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 100]
            )),
        showlegend=False,
        title="Safety Monitoring Coverage",
        height=300
    )

    return fig

def create_realtime_power_chart(devices):
    """Create real-time power consumption chart"""
    device_names = list(devices.keys())
    power_values = [devices[name]['power'] for name in device_names]
    colors = ['#ef4444', '#f59e0b', '#3b82f6', '#10b981']

    fig = go.Figure(data=[
        go.Bar(
            x=device_names,
            y=power_values,
            marker_color=colors,
            text=[f'{p:.1f}W' for p in power_values],
            textposition='auto'
        )
    ])

    fig.update_layout(
        title="Real-time Power Consumption",
        xaxis_title="Devices",
        yaxis_title="Power (W)",
        height=300
    )

    return fig

def create_weekly_health_trends():
    """Create weekly health trends for caregiver dashboard"""
    days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    heart_rate = [72, 75, 73, 78, 74, 76, 75]
    activity = [6, 7, 5, 8, 7, 9, 6]

    fig = make_subplots(
        rows=2, cols=1,
        subplot_titles=('Heart Rate (BPM)', 'Activity Level'),
        shared_xaxes=True
    )

    fig.add_trace(
        go.Scatter(x=days, y=heart_rate, mode='lines+markers', name='Heart Rate'),
        row=1, col=1
    )

    fig.add_trace(
        go.Scatter(x=days, y=activity, mode='lines+markers', name='Activity'),
        row=2, col=1
    )

    fig.update_layout(height=400, showlegend=False)
    return fig

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        if 'numa_system' in st.session_state:
            numa = st.session_state.numa_system
            numa['hardware'].cleanup()
            numa['voice'].stop_listening()
