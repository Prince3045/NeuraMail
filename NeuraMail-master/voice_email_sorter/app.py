"""
Flask API Server for Voice Email ML
Connects the frontend website to the Python backend
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import sys
import tempfile
import traceback
from gmail_manager import GmailManager
from nlp_intent import IntentDetector
import speech_recognition as sr

app = Flask(__name__, static_folder='.', static_url_path='')
CORS(app, resources={r"/*": {"origins": "*"}})  # Allow all origins

# Initialize components
gmail_manager = None
intent_detector = None

def init_components():
    """Initialize Gmail Manager and Intent Detector"""
    global gmail_manager, intent_detector
    try:
        if gmail_manager is None:
            gmail_manager = GmailManager()
        if intent_detector is None:
            intent_detector = IntentDetector()
        return True, "Components initialized successfully"
    except Exception as e:
        error_msg = str(e)
        print(f"Initialization error: {error_msg}")
        print(traceback.format_exc())
        return False, error_msg

# Initialize on startup (but don't fail if credentials missing)
try:
    init_components()
except:
    pass  # Will initialize when user clicks init

@app.route('/')
def index():
    """Serve the main HTML file"""
    return send_from_directory('.', 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    """Serve static files (CSS, JS, etc.)"""
    try:
        return send_from_directory('.', path)
    except:
        return "File not found", 404

@app.route('/api/health', methods=['GET', 'OPTIONS'])
def health_check():
    """Health check endpoint"""
    if request.method == 'OPTIONS':
        return '', 200
    
    return jsonify({
        'status': 'healthy',
        'gmail_connected': gmail_manager is not None and gmail_manager.service is not None,
        'intent_detector_ready': intent_detector is not None,
        'message': 'Backend is running'
    })

@app.route('/api/init', methods=['POST'])
def initialize():
    """Initialize Gmail connection"""
    global gmail_manager
    try:
        success, message = init_components()
        if success:
            try:
                user_email = gmail_manager.get_email_address()
                return jsonify({
                    'success': True,
                    'message': message,
                    'email': user_email
                })
            except Exception as e:
                return jsonify({
                    'success': True,
                    'message': message,
                    'email': 'Connected (email not available)'
                })
        else:
            return jsonify({
                'success': False,
                'message': message
            }), 500
    except Exception as e:
        error_msg = str(e)
        print(f"Init error: {error_msg}")
        return jsonify({
            'success': False,
            'message': f'Initialization error: {error_msg}'
        }), 500

@app.route('/api/process-command', methods=['POST', 'OPTIONS'])
def process_command():
    """Process a text command"""
    if request.method == 'OPTIONS':
        return '', 200
    
    try:
        data = request.get_json() or {}
        command_text = data.get('command', '').strip()
        print(f"Received command: {command_text}")
        
        if not command_text:
            return jsonify({
                'success': False,
                'message': 'No command provided'
            }), 400
        
        # Initialize if needed
        if not gmail_manager or not intent_detector:
            success, msg = init_components()
            if not success:
                return jsonify({
                    'success': False,
                    'message': f'Backend not initialized: {msg}'
                }), 500
        
        # Detect intent
        intent_result = intent_detector.detect_intent(command_text)
        
        # Execute command
        result = execute_gmail_command(intent_result)
        
        return jsonify({
            'success': True,
            'intent': intent_result,
            'result': result
        })
        
    except Exception as e:
        error_msg = str(e)
        print(f"Process command error: {error_msg}")
        print(traceback.format_exc())
        return jsonify({
            'success': False,
            'message': f'Error processing command: {error_msg}'
        }), 500

@app.route('/api/process-voice', methods=['POST'])
def process_voice():
    """Process voice audio and execute command"""
    try:
        if 'audio' not in request.files:
            return jsonify({
                'success': False,
                'message': 'No audio file provided'
            }), 400
        
        audio_file = request.files['audio']
        
        # Save audio temporarily
        temp_dir = tempfile.gettempdir()
        audio_path = os.path.join(temp_dir, 'temp_audio.wav')
        audio_file.save(audio_path)
        
        # Convert speech to text
        recognizer = sr.Recognizer()
        try:
            with sr.AudioFile(audio_path) as source:
                audio = recognizer.record(source)
        except Exception as e:
            if os.path.exists(audio_path):
                os.remove(audio_path)
            return jsonify({
                'success': False,
                'message': f'Error reading audio file: {str(e)}'
            }), 400
        
        try:
            command_text = recognizer.recognize_google(audio)
        except sr.UnknownValueError:
            if os.path.exists(audio_path):
                os.remove(audio_path)
            return jsonify({
                'success': False,
                'message': 'Could not understand audio'
            }), 400
        except sr.RequestError as e:
            if os.path.exists(audio_path):
                os.remove(audio_path)
            return jsonify({
                'success': False,
                'message': f'Speech recognition error: {str(e)}'
            }), 500
        
        # Clean up temp file
        try:
            if os.path.exists(audio_path):
                os.remove(audio_path)
        except:
            pass
        
        # Initialize if needed
        if not gmail_manager or not intent_detector:
            success, msg = init_components()
            if not success:
                return jsonify({
                    'success': False,
                    'message': f'Backend not initialized: {msg}'
                }), 500
        
        # Detect intent
        intent_result = intent_detector.detect_intent(command_text)
        
        # Execute command
        result = execute_gmail_command(intent_result)
        
        return jsonify({
            'success': True,
            'recognized_text': command_text,
            'intent': intent_result,
            'result': result
        })
        
    except Exception as e:
        error_msg = str(e)
        print(f"Process voice error: {error_msg}")
        return jsonify({
            'success': False,
            'message': f'Error processing voice: {error_msg}'
        }), 500

@app.route('/api/list-emails', methods=['POST'])
def list_emails():
    """List emails based on query"""
    try:
        data = request.get_json() or {}
        query = data.get('query', '')
        label = data.get('label', '')
        max_results = data.get('max_results', 10)
        
        if not gmail_manager:
            return jsonify({
                'success': False,
                'message': 'Gmail not initialized'
            }), 500
        
        emails = gmail_manager.list_emails(query=query, label=label, max_results=max_results)
        
        return jsonify({
            'success': True,
            'emails': emails,
            'count': len(emails)
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error listing emails: {str(e)}'
        }), 500

@app.route('/api/get-commands', methods=['GET'])
def get_commands():
    """Get list of available commands"""
    return jsonify({
        'success': True,
        'commands': [
            {'text': 'Show unread emails', 'category': 'view'},
            {'text': 'Show important emails', 'category': 'view'},
            {'text': 'Show promotional emails', 'category': 'view'},
            {'text': 'Show starred emails', 'category': 'view'},
            {'text': 'Delete promotional mails', 'category': 'delete'},
            {'text': 'Delete social emails', 'category': 'delete'},
            {'text': 'Star important mails', 'category': 'organize'},
            {'text': 'Compose email', 'category': 'compose'}
        ]
    })

def execute_gmail_command(intent_result):
    """Execute Gmail operation based on intent"""
    intent = intent_result.get('intent')
    
    if not intent:
        return {
            'success': False,
            'message': 'Could not detect intent'
        }
    
    try:
        if intent == 'show':
            label = intent_result.get('label', '')
            query = intent_result.get('query', '')
            emails = gmail_manager.list_emails(query=query, label=label, max_results=10)
            return {
                'success': True,
                'action': 'show',
                'emails': emails,
                'count': len(emails),
                'message': f'Found {len(emails)} emails'
            }
        
        elif intent == 'delete':
            label = intent_result.get('label', '')
            query = intent_result.get('query', '')
            deleted_count = gmail_manager.delete_emails(query=query, label=label)
            return {
                'success': True,
                'action': 'delete',
                'count': deleted_count,
                'message': f'Deleted {deleted_count} emails'
            }
        
        elif intent == 'star':
            label = intent_result.get('label', '')
            query = intent_result.get('query', '')
            starred_count = gmail_manager.star_emails(query=query, label=label)
            return {
                'success': True,
                'action': 'star',
                'count': starred_count,
                'message': f'Starred {starred_count} emails'
            }
        
        elif intent == 'compose':
            to_email = intent_result.get('to_email')
            subject = intent_result.get('subject', 'No Subject')
            body = intent_result.get('body', '')
            
            if not to_email or not body:
                return {
                    'success': False,
                    'message': 'Missing email or body for compose'
                }
            
            success = gmail_manager.compose_email(to_email, subject, body)
            return {
                'success': success,
                'action': 'compose',
                'message': 'Email sent successfully' if success else 'Failed to send email'
            }
        
        else:
            return {
                'success': False,
                'message': f'Unknown intent: {intent}'
            }
    
    except Exception as e:
        error_msg = str(e)
        print(f"Execute command error: {error_msg}")
        return {
            'success': False,
            'message': f'Error executing command: {error_msg}'
        }

if __name__ == '__main__':
    print("=" * 60)
    print("🚀 Voice Email ML API Server Starting...")
    print("=" * 60)
    print("\n📡 API Endpoints:")
    print("   GET  /api/health - Health check")
    print("   POST /api/init - Initialize Gmail connection")
    print("   POST /api/process-command - Process text command")
    print("   POST /api/process-voice - Process voice command")
    print("   POST /api/list-emails - List emails")
    print("   GET  /api/get-commands - Get available commands")
    print("\n🌐 Frontend: http://localhost:5000")
    print("=" * 60)
    
    app.run(debug=True, port=5000, host='0.0.0.0')
