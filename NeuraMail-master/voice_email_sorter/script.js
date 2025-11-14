// ============================================
// Core UI Functions
// ============================================

// Smooth scrolling for navigation links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Mobile menu toggle
const hamburger = document.querySelector('.hamburger');
const navLinks = document.querySelector('.nav-links');

if (hamburger) {
    hamburger.addEventListener('click', () => {
        navLinks.classList.toggle('active');
    });
}

// Scroll animations
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -100px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, observerOptions);

// Observe all cards and sections
document.querySelectorAll('.about-card, .step, .feature-card').forEach(el => {
    el.style.opacity = '0';
    el.style.transform = 'translateY(30px)';
    el.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
    observer.observe(el);
});

// Navbar background on scroll
window.addEventListener('scroll', () => {
    const navbar = document.querySelector('.navbar');
    if (navbar) {
        if (window.scrollY > 50) {
            navbar.style.background = 'rgba(10, 14, 39, 0.98)';
        } else {
            navbar.style.background = 'rgba(10, 14, 39, 0.95)';
        }
    }
});

// Parallax effect for hero section
window.addEventListener('scroll', () => {
    const scrolled = window.pageYOffset;
    const heroBackground = document.querySelector('.hero-background');
    if (heroBackground) {
        heroBackground.style.transform = `translateY(${scrolled * 0.5}px)`;
    }
});

// Add active class to nav links on scroll
const sections = document.querySelectorAll('section[id]');
window.addEventListener('scroll', () => {
    const scrollY = window.pageYOffset;
    
    sections.forEach(section => {
        const sectionHeight = section.offsetHeight;
        const sectionTop = section.offsetTop - 100;
        const sectionId = section.getAttribute('id');
        const navLink = document.querySelector(`.nav-links a[href="#${sectionId}"]`);
        
        if (scrollY > sectionTop && scrollY <= sectionTop + sectionHeight) {
            document.querySelectorAll('.nav-links a').forEach(link => {
                link.classList.remove('active');
            });
            if (navLink) {
                navLink.classList.add('active');
            }
        }
    });
});

// Typing animation for hero card
function typeWriter(element, text, speed = 50) {
    if (!element) return;
    let i = 0;
    element.textContent = '';
    function type() {
        if (i < text.length) {
            element.textContent += text.charAt(i);
            i++;
            setTimeout(type, speed);
        }
    }
    type();
}

// Initialize typing animation on load
window.addEventListener('load', () => {
    const commandElement = document.querySelector('.floating-card .command');
    if (commandElement) {
        setTimeout(() => {
            typeWriter(commandElement, 'show unread emails', 100);
        }, 1000);
    }
});

// Add active link styling
const style = document.createElement('style');
style.textContent = `
    .nav-links a.active {
        color: var(--primary-color);
        border-bottom: 2px solid var(--primary-color);
    }
`;
document.head.appendChild(style);

// ============================================
// API Integration - Connect Frontend to Backend
// ============================================

// Detect API URL - try localhost:5000 first, then fallback to current origin
const API_BASE_URL = (window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1') 
    ? 'http://localhost:5000/api' 
    : window.location.origin + '/api';

console.log('API Base URL:', API_BASE_URL);
console.log('Current location:', window.location.href);
let isConnected = false;
let demoRunning = false;
let isRecording = false;

// Update connection status
function updateConnectionStatus(connected, message = '') {
    const statusEl = document.getElementById('connection-status');
    const statusText = document.getElementById('status-text');
    
    if (statusEl && statusText) {
        if (connected) {
            statusEl.innerHTML = '<i class="fas fa-circle" style="color: #10b981;"></i> <span>Connected</span>';
            isConnected = true;
        } else {
            statusEl.innerHTML = '<i class="fas fa-circle" style="color: #ef4444;"></i> <span>Disconnected</span>';
            isConnected = false;
        }
        if (message) {
            statusText.textContent = message;
        }
    }
}

// Check if backend is running
async function checkBackendHealth() {
    try {
        const controller = new AbortController();
        const timeoutId = setTimeout(() => controller.abort(), 3000); // 3 second timeout
        
        const response = await fetch(`${API_BASE_URL}/health`, {
            method: 'GET',
            headers: { 'Content-Type': 'application/json' },
            signal: controller.signal
        });
        
        clearTimeout(timeoutId);
        
        if (!response.ok) {
            throw new Error(`HTTP ${response.status}`);
        }
        
        const data = await response.json();
        const healthy = data.status === 'healthy';
        updateConnectionStatus(healthy);
        return healthy;
    } catch (error) {
        if (error.name === 'AbortError') {
            console.error('Backend health check timeout');
        } else {
            console.error('Backend not available:', error);
        }
        updateConnectionStatus(false);
        return false;
    }
}

// Initialize Gmail connection
async function initializeConnection() {
    // First check if backend is running
    const isHealthy = await checkBackendHealth();
    if (!isHealthy) {
        addTerminalLine('❌', 'Backend server not running!', 'error');
        addTerminalLine('', 'Please start the backend: python app.py', 'info');
        addTerminalLine('', 'Then try connecting again.', 'info');
        return false;
    }
    
    try {
        addTerminalLine('🔄', 'Initializing Gmail connection...', 'info');
        
        const controller = new AbortController();
        const timeoutId = setTimeout(() => controller.abort(), 60000); // 60 second timeout for OAuth
        
        const response = await fetch(`${API_BASE_URL}/init`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            signal: controller.signal
        });
        
        clearTimeout(timeoutId);
        
        if (!response.ok) {
            const errorText = await response.text();
            throw new Error(`HTTP ${response.status}: ${errorText}`);
        }
        
        const data = await response.json();
        
        if (data.success) {
            addTerminalLine('✅', `Connected to: ${data.email || 'Gmail'}`, 'success');
            addTerminalLine('✅', 'Gmail API ready! You can now use commands.', 'success');
            updateConnectionStatus(true, 'Connected');
            return true;
        } else {
            addTerminalLine('❌', `Error: ${data.message}`, 'error');
            if (data.message.includes('credentials.json')) {
                addTerminalLine('', 'Please check SETUP_CREDENTIALS.md for OAuth setup', 'info');
            }
            updateConnectionStatus(false);
            return false;
        }
    } catch (error) {
        if (error.name === 'AbortError') {
            addTerminalLine('❌', 'Connection timeout. OAuth may be taking too long.', 'error');
        } else if (error.message.includes('Failed to fetch') || error.message.includes('NetworkError')) {
            addTerminalLine('❌', 'Cannot connect to backend server.', 'error');
            addTerminalLine('', 'Make sure "python app.py" is running', 'info');
        } else {
            addTerminalLine('❌', `Connection error: ${error.message}`, 'error');
        }
        updateConnectionStatus(false);
        return false;
    }
}

// Process text command
async function processCommand(commandText) {
    if (!commandText || !commandText.trim()) {
        addTerminalLine('⚠️', 'Please enter a command', 'error');
        return;
    }
    
    // Check if backend is connected first
    const isHealthy = await checkBackendHealth();
    if (!isHealthy) {
        addTerminalLine('❌', 'Backend server not running. Please start: python app.py', 'error');
        addTerminalLine('', 'Then click "Connect" button above.', 'info');
        return;
    }
    
    try {
        addTerminalLine('🎙️', `You said: "${commandText}"`, 'command');
        addTerminalLine('🔄', 'Processing command...', 'info');
        
        const controller = new AbortController();
        const timeoutId = setTimeout(() => controller.abort(), 30000); // 30 second timeout
        
        const response = await fetch(`${API_BASE_URL}/process-command`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ command: commandText }),
            signal: controller.signal
        });
        
        clearTimeout(timeoutId);
        
        if (!response.ok) {
            const errorText = await response.text();
            throw new Error(`HTTP ${response.status}: ${errorText}`);
        }
        
        const data = await response.json();
        
        if (data.success) {
            // Show intent detection
            if (data.intent) {
                const intent = data.intent.intent || 'UNKNOWN';
                const label = data.intent.label || '';
                addTerminalLine('🧠', `Analyzing command: "${commandText}"`, 'info');
                addTerminalLine('📊', `Intent: ${intent.toUpperCase()}${label ? ' | Label: ' + label.toUpperCase() : ''}`, 'info');
            }
            
            // Show result
            if (data.result) {
                if (data.result.action === 'show' && data.result.emails) {
                    addTerminalLine('✅', `Found ${data.result.count} email(s)`, 'success');
                    // Display emails
                    data.result.emails.slice(0, 5).forEach((email, idx) => {
                        const sender = email.sender.split('<')[0].trim() || email.sender;
                        const subject = email.subject.length > 40 ? email.subject.substring(0, 40) + '...' : email.subject;
                        addTerminalLine('', `${idx + 1}. ${subject} - ${sender}`, '');
                    });
                    if (data.result.count > 5) {
                        addTerminalLine('', `... and ${data.result.count - 5} more`, '');
                    }
                } else {
                    addTerminalLine('✅', data.result.message || 'Command executed successfully', 'success');
                }
            }
        } else {
            addTerminalLine('❌', data.message || 'Command failed', 'error');
        }
    } catch (error) {
        if (error.name === 'AbortError') {
            addTerminalLine('❌', 'Request timeout. Backend may be slow or unresponsive.', 'error');
        } else if (error.message.includes('Failed to fetch') || error.message.includes('NetworkError')) {
            addTerminalLine('❌', 'Cannot connect to backend server.', 'error');
            addTerminalLine('', 'Make sure "python app.py" is running on port 5000', 'info');
        } else {
            addTerminalLine('❌', `Error: ${error.message}`, 'error');
        }
        console.error('Process command error:', error);
        updateConnectionStatus(false);
    }
}

// Execute quick command
async function executeQuickCommand(command) {
    addTerminalLine('⚡', `Executing: "${command}"`, 'info');
    await processCommand(command);
}

// ============================================
// Voice Commands (Browser Web Speech API)
// ============================================

const BrowserSpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
let recognitionInstance = null;
let speechResultReceived = false;

function startVoiceRecognition() {
    if (!BrowserSpeechRecognition) {
        addTerminalLine('⚠️', 'Voice commands require a browser with Web Speech API (Chrome/Edge).', 'error');
        addTerminalLine('', 'You can still type commands or use the quick buttons.', 'info');
        return;
    }

    if (isRecording) {
        return;
    }

    recognitionInstance = new BrowserSpeechRecognition();
    recognitionInstance.lang = 'en-US';
    recognitionInstance.interimResults = false;
    recognitionInstance.maxAlternatives = 1;
    speechResultReceived = false;

    recognitionInstance.onstart = () => {
        isRecording = true;
        addTerminalLine('🎙️', 'Listening... Speak your command', 'info');
        const voiceBtn = document.getElementById('voice-btn');
        const voiceBtnText = document.getElementById('voice-btn-text');
        if (voiceBtn) voiceBtn.classList.add('recording');
        if (voiceBtnText) voiceBtnText.textContent = 'Stop';
    };

    recognitionInstance.onerror = (event) => {
        let message = 'Voice recognition error';
        if (event.error === 'not-allowed') {
            message = 'Microphone access denied. Please allow microphone permissions.';
        } else if (event.error === 'no-speech') {
            message = 'No speech detected. Please try again.';
        } else if (event.error === 'network') {
            message = 'Network error during speech recognition.';
        }
        addTerminalLine('❌', message, 'error');
    };

    recognitionInstance.onresult = (event) => {
        speechResultReceived = true;
        const transcript = event.results[0][0].transcript.trim();
        addTerminalLine('🎙️', `Heard: "${transcript}"`, 'command');
        processCommand(transcript);
    };

    recognitionInstance.onend = () => {
        const voiceBtn = document.getElementById('voice-btn');
        const voiceBtnText = document.getElementById('voice-btn-text');
        if (voiceBtn) voiceBtn.classList.remove('recording');
        if (voiceBtnText) voiceBtnText.textContent = 'Voice';

        if (!speechResultReceived) {
            addTerminalLine('⚠️', 'No speech detected. Try again.', 'error');
        }
        isRecording = false;
        recognitionInstance = null;
    };

    try {
        recognitionInstance.start();
    } catch (error) {
        addTerminalLine('❌', `Unable to start voice recognition: ${error.message}`, 'error');
        isRecording = false;
        recognitionInstance = null;
    }
}

function stopVoiceRecognition(showMessage = true) {
    if (recognitionInstance && isRecording) {
        recognitionInstance.stop();
    }
    if (showMessage) {
        addTerminalLine('ℹ️', 'Voice command cancelled.', 'info');
    }
}

function toggleVoiceRecognition() {
    if (!BrowserSpeechRecognition) {
        addTerminalLine('⚠️', 'Voice commands require Chrome/Edge (Web Speech API).', 'error');
        addTerminalLine('', 'Try typing the command or use quick buttons.', 'info');
        return;
    }

    if (!isRecording) {
        startVoiceRecognition();
    } else {
        stopVoiceRecognition(true);
    }
}

// Terminal functions
function addTerminalLine(icon, text, type = '') {
    const terminalOutput = document.getElementById('terminal-output');
    if (!terminalOutput) return;
    
    const line = document.createElement('div');
    line.className = `terminal-line ${type}`;
    
    if (icon) {
        line.innerHTML = `<span class="prompt">${icon}</span><span class="command">${text}</span>`;
    } else {
        line.innerHTML = `<span class="prompt">$</span><span class="command">${text}</span>`;
    }
    
    terminalOutput.appendChild(line);
    terminalOutput.scrollTop = terminalOutput.scrollHeight;
}

function clearTerminal() {
    const terminalOutput = document.getElementById('terminal-output');
    if (terminalOutput) {
        terminalOutput.innerHTML = '';
        addTerminalLine('', 'Terminal cleared', 'info');
    }
}

function resetDemo() {
    demoRunning = false;
    const terminalOutput = document.getElementById('terminal-output');
    if (terminalOutput) {
        terminalOutput.innerHTML = `
            <div class="terminal-line">
                <span class="prompt">$</span>
                <span class="command">python app.py</span>
            </div>
            <div class="terminal-line info">
                🔄 Ready. Type a command or use quick commands above.
            </div>
        `;
    }
}

// Enhanced demo with real API calls
async function runDemo() {
    if (demoRunning) return;
    demoRunning = true;
    
    const terminalOutput = document.getElementById('terminal-output');
    if (!terminalOutput) {
        demoRunning = false;
        return;
    }
    
    // Check backend health
    const backendAvailable = await checkBackendHealth();
    
    if (!backendAvailable) {
        terminalOutput.innerHTML = `
            <div class="terminal-line error">
                ⚠️ Backend server not running!
            </div>
            <div class="terminal-line">
                Please start the backend server: <span class="command">python app.py</span>
            </div>
            <div class="terminal-line info">
                Then click "Connect" button to initialize.
            </div>
        `;
        demoRunning = false;
        return;
    }
    
    // Initialize
    terminalOutput.innerHTML = `
        <div class="terminal-line">
            <span class="prompt">$</span>
            <span class="command">python app.py</span>
        </div>
    `;
    
    // Initialize backend
    const initialized = await initializeConnection();
    
    if (initialized) {
        // Run demo command
        setTimeout(async () => {
            await processCommand('show unread emails');
            setTimeout(() => {
                demoRunning = false;
            }, 2000);
        }, 1000);
    } else {
        demoRunning = false;
    }
}

// Add command input functionality
function addCommandInput() {
    const terminalOutput = document.getElementById('terminal-output');
    if (!terminalOutput) return;
    
    // Remove existing input if any
    const existingInput = document.getElementById('command-input');
    if (existingInput) existingInput.parentElement.remove();
    
    const inputLine = document.createElement('div');
    inputLine.className = 'terminal-line';
    inputLine.innerHTML = `
        <span class="prompt">$</span>
        <input type="text" id="command-input" class="command-input" placeholder="Type your command here..." autofocus>
    `;
    terminalOutput.appendChild(inputLine);
    
    const input = document.getElementById('command-input');
    if (input) {
        input.addEventListener('keypress', async (e) => {
            if (e.key === 'Enter') {
                const command = input.value.trim();
                if (command) {
                    input.disabled = true;
                    await processCommand(command);
                    inputLine.remove();
                    setTimeout(() => addCommandInput(), 500);
                }
            }
        });
        
        input.focus();
    }
}

// Initialize on page load
window.addEventListener('load', async () => {
    // Show initial message
    addTerminalLine('', 'Voice Email ML Terminal Ready', 'info');
    addTerminalLine('', 'Start backend: python app.py', 'info');
    addTerminalLine('', 'Then click "Connect" button to initialize Gmail', 'info');
    
    // Check backend health
    const backendAvailable = await checkBackendHealth();
    
    if (backendAvailable) {
        addTerminalLine('✅', 'Backend server detected!', 'success');
        // Don't auto-initialize - let user click Connect button
    } else {
        addTerminalLine('⚠️', 'Backend server not detected. Start it with: python app.py', 'error');
        addTerminalLine('', 'Then click "Connect" button above.', 'info');
    }
    
    // Add command input to demo terminal
    setTimeout(() => {
        addCommandInput();
    }, 2000);
    
    // Check connection status periodically (only if page is visible)
    setInterval(async () => {
        if (!document.hidden) {
            await checkBackendHealth();
        }
    }, 15000); // Every 15 seconds
});

// Add CSS for command input and other styles
const inputStyle = document.createElement('style');
inputStyle.textContent = `
    .command-input {
        background: transparent;
        border: none;
        color: var(--text-primary);
        font-family: 'Courier New', monospace;
        font-size: 0.9rem;
        outline: none;
        width: 100%;
        flex: 1;
        margin-left: 5px;
    }
    .terminal-line.error {
        color: #ef4444;
    }
    #voice-btn.recording {
        background: #ef4444 !important;
        animation: pulse 1s infinite;
    }
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.7; }
    }
    .quick-commands-panel {
        background: var(--bg-card);
        border-radius: 16px;
        padding: 1.5rem;
        margin-bottom: 2rem;
        border: 1px solid rgba(0, 212, 255, 0.1);
    }
    .quick-commands-panel h3 {
        color: var(--primary-color);
        margin-bottom: 1rem;
        font-size: 1.2rem;
    }
    .commands-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
        gap: 1rem;
    }
    .quick-cmd-btn {
        padding: 0.8rem 1rem;
        background: var(--bg-darker);
        border: 1px solid rgba(0, 212, 255, 0.2);
        border-radius: 8px;
        color: var(--text-primary);
        cursor: pointer;
        transition: all 0.3s;
        display: flex;
        align-items: center;
        gap: 0.5rem;
        font-size: 0.9rem;
    }
    .quick-cmd-btn:hover {
        background: var(--gradient-2);
        border-color: var(--primary-color);
        transform: translateY(-2px);
    }
    .quick-cmd-btn.danger:hover {
        background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
    }
    .connection-status {
        margin-left: auto;
        font-size: 0.85rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    .demo-btn.primary {
        background: var(--gradient-2);
    }
`;
document.head.appendChild(inputStyle);
