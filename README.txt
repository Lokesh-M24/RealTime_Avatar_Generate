REAL-TIME CHARACTER MATCHER - COMPLETE OFFLINE SYSTEM
========================================================

OVERVIEW:
This system detects a person in front of a camera in real-time, analyzes their age, gender, skin tone, and hair color, then selects the most matching 3D character from 10 pre-imported Unity models.

FEATURES:
✓ Real-time face detection and attribute analysis
✓ Age, gender, skin tone, hair color estimation
✓ Character matching system with 10 3D models
✓ Single-person lock mechanism
✓ Completely offline operation
✓ Socket communication between Python and Unity
✓ Future-ready for motion tracking

QUICK START:
============
1. Double-click "run_offline.bat" - This will:
   - Auto-install Python dependencies
   - Start the face detection system
   - Show instructions for Unity setup

2. Open Unity Hub and add the project:
   - Click "Add" in Unity Hub
   - Navigate to: [PROJECT_FOLDER]/unity_project/
   - Open the project

3. In Unity:
   - Open Assets/Scenes/MainScene.unity
   - Press the Play button
   - Stand in front of your camera

DETAILED SETUP:
===============

PYTHON SETUP:
- Run "python_cv/install.bat" to install dependencies
- Run "python_cv/run_detection.bat" to start detection
- Press 'q' in the camera window to quit

UNITY SETUP:
- Import 10 character models into Assets/Models/
- Assign models in CharacterSelector component
- Configure attributes for each model
- Run the scene

SYSTEM ARCHITECTURE:
===================
📂 RealTimeCharacterMatcher/
├── 📂 python_cv/
│   ├── main.py              # Main detection script
│   ├── detector.py          # Face attribute detection
│   ├── send_to_unity.py     # Unity communication
│   ├── requirements.txt     # Python dependencies
│   ├── install.bat          # Auto-installer
│   └── run_detection.bat    # Run script
├── 📂 unity_project/
│   ├── 📂 Assets/
│   │   ├── 📂 Models/       # 3D character models (add your models here)
│   │   ├── 📂 Scripts/
│   │   │   ├── DataReceiver.cs      # Receives Python data
│   │   │   ├── CharacterSelector.cs # Character matching
│   │   │   └── SceneManager.cs      # Scene management
│   │   └── 📂 Scenes/
│   │       └── MainScene.unity      # Main scene
│   └── 📂 ProjectSettings/
├── run_offline.bat          # Complete system launcher
└── README.txt              # This file

COMMUNICATION:
==============
The system uses two communication methods:
1. Socket communication (primary) - Real-time data transfer
2. File-based communication (fallback) - attributes.json file

DATA FORMAT:
============
{
  "age": 25,
  "gender": "male",
  "skin_tone": "light",
  "hair_color": "black",
  "timestamp": 1234567890.123
}

CHARACTER MODELS:
=================
To add your own 3D models:
1. Import models into Assets/Models/
2. In Unity Inspector, assign models to CharacterSelector
3. Configure each model's attributes:
   - Gender: "male" or "female"
   - Skin Tone: "very_light", "light", "medium", "dark", "very_dark"
   - Hair Color: "black", "brown", "blonde", "red", "gray"
   - Age Range: minAge and maxAge values

CONTROLS:
=========
Python Window:
- 'q' = Quit detection
- ESC = Close window

Unity:
- 'R' = Reset system
- ESC = Quit application

TROUBLESHOOTING:
================
1. Python Issues:
   - Ensure Python 3.8+ is installed
   - Run install.bat as administrator if needed
   - Check camera permissions

2. Unity Issues:
   - Ensure Unity 2022.3+ is installed
   - Import Newtonsoft.Json package if needed
   - Check console for errors

3. Communication Issues:
   - Check if attributes.json is being created
   - Ensure both Python and Unity are running
   - Check firewall settings for socket communication

4. No Character Display:
   - Assign character models in CharacterSelector
   - Check model configurations
   - Verify scene setup

FUTURE ENHANCEMENTS:
===================
- Motion tracking integration ready
- Socket communication expandable
- Character animation system prepared
- Multiple camera support possible

TECHNICAL REQUIREMENTS:
======================
- Windows 10/11
- Python 3.8+
- Unity 2022.3+
- Webcam
- 4GB RAM

SYSTEM COMPONENTS CREATED:
=========================
✓ Python CV system with MediaPipe face detection
✓ Real-time attribute analysis (age, gender, skin tone, hair color)
✓ Unity 3D character selection system
✓ Socket and file-based communication
✓ Single-person lock mechanism
✓ Automatic installation scripts
✓ Complete project structure
✓ Unity scene with camera and lighting setup
✓ Character manager with placeholder models
✓ UI system for status display
✓ Motion tracking preparation hooks

The system is ready to run! Simply execute run_offline.bat to start.