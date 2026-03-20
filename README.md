# Video Optimization

- Automatic optimization of video parameters
- Re-encoding with H.264 codec (CRF 23) for efficient compression
- Automatic downscaling to 720p when resolution exceeds HD
- AAC audio encoding at 128 kbps
- Fast start flag for web streaming compatibility
- Error handling with detailed messages
- Colorful, styled terminal interface
- Support for multiple video formats

![Video Optimization Cover](public/cover.png)

## Requirements

- Python 3.8 or higher
- pip (Python package manager)
- ffmpeg (library for audio and video processing)

## Installation

1. Clone the repository or download the project files.

```bash
git clone git@github.com:hectorOliSan/optimize-video.git
```

2. Create a virtual environment:

```bash
python -m venv .venv
```

3. Activate the virtual environment:

```bash
source .venv/bin/activate     # Linux/macOS
.venv\Scripts\activate        # Windows
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

## Project Structure

```
optimize-video/
├── output/              # Directory where optimized video files are stored
├── main.py              # Main file with optimization logic
├── decorators.py        # Decorators for error handling and styling
├── requirements.txt     # Project dependencies
├── .gitignore
└── README.md
```

### Dependencies

- `ffmpeg-python`: Python wrapper for FFmpeg to process and optimize video files
- `rich`: Library for terminal styling and colors

## Usage

```bash
python main.py <video_file>
```

- `<video_file>`: Path to the video file to optimize.

### Example

```bash
python main.py video.mp4
```

## Output

Optimized files are saved in the `output/` directory, which is created automatically if it doesn't exist.
