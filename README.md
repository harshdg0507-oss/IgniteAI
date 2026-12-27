<<<<<<< HEAD
# IgniteAI – Augmented Reality Video Project

## 📌 Project Overview

IgniteAI is a Python-based Augmented Reality (AR) project that combines live webcam footage with a pre-recorded video using colour detection and image processing.

The project uses OpenCV to identify a specific colour range in the video and replace that region with the live webcam background, creating an augmented reality effect.

The project also integrates audio playback using Pygame.

## 🚀 Features

- Live webcam integration.
- Fullscreen AR video display.
- Colour detection using HSV masking.
- Real-time video and webcam blending.
- Background replacement effect.
- Abdul Kalam voice audio integration.
- Keyboard-based video controls.
- Pause, resume and restart functionality.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OpenCV | Image processing and video capture |
| NumPy | Array and image operations |
| Pygame | Audio playback |
| PyAutoGUI | Screen dimension detection |

## 📁 Project Structure

```text
IgniteAI/
│
├── ai.py
├── apj.mp4
├── abdul_kalam_voice.mp3
└── README.md
```

**Important:** Keep the video and audio files in the same directory as `ai.py`.

## 💻 Installation and Setup

### Step 1: Install Python

Install Python 3 if it is not already installed.

Verify installation:

```bash
python --version
```

### Step 2: Open the Project

Open the IgniteAI folder in VS Code.

Open the integrated terminal:

`Terminal → New Terminal`

### Step 3: Install Required Libraries

Execute:

```bash
pip install opencv-python numpy pygame pyautogui
```

### Step 4: Run the Project

Execute:

```bash
python ai.py
```

Alternatively:

```bash
py ai.py
```

## 🎮 Keyboard Controls

| Key | Action |
|---|---|
| S | Start video and audio |
| P | Pause / Resume |
| R | Restart video and audio |
| ESC | Exit the application |

## ⚙️ How It Works

1. The webcam captures live video.
2. OpenCV processes the video frames.
3. The recorded video is converted from BGR to HSV colour space.
4. A colour mask identifies the selected colour range.
5. The selected colour region is replaced with the live webcam footage.
6. Both frames are combined to produce the AR effect.
7. Pygame plays the external audio simultaneously.

## 🔧 Troubleshooting

**1. ModuleNotFoundError**

Install the missing libraries:

```bash
pip install opencv-python numpy pygame pyautogui
```

**2. Webcam not opening**

- Check camera permissions in Windows settings.
- Ensure no other application is using the webcam.
- Check whether your webcam is connected.

**3. Video not found**

Ensure `apj.mp4` is in the same folder as `ai.py`.

**4. Audio not playing**

Ensure `abdul_kalam_voice.mp3` exists in the project folder and Pygame is installed.

**5. Application not displaying correctly**

Check your display resolution and webcam availability.

## 📌 Important Notes

- A working webcam is required.
- Keep the video and audio filenames unchanged unless you also update their paths in `ai.py`.
- Run the program from the project directory.
- Press ESC to close the application safely.

## 👨‍💻 Project Information

**Project Name:** IgniteAI  
**Project Type:** Python – Augmented Reality  
**Primary Domain:** Computer Vision and Image Processing

---

*IgniteAI – Exploring Augmented Reality through Python and Computer Vision.*
=======
# IgniteAI
Python-based Augmented Reality Video Project
>>>>>>> c50227cb11a231d737cba2a6f9ae9275a533e3ce
