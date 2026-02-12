# System Monitor

Python program to monitor CPU, RAM memory and GPU usage in real-time.

## Features

- 📊 CPU usage monitoring (total and per-core)
- 💾 RAM and SWAP memory monitoring
- 🎮 GPU monitoring (NVIDIA compatible)
- 📈 Visualization with progress bars
- 🔄 Continuous mode with automatic updates
- 📋 List of top resource-consuming processes
- 🎯 Interactive mode with menu
- 🌐 Multi-language support (English and Spanish)

## Requirements

- Python 3.6 or higher
- psutil (for CPU and memory)
- GPUtil (for NVIDIA GPU)

## Installation

1. Install dependencies:

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install psutil GPUtil
```

## Usage

When you run the program, you'll be prompted to select your preferred language (English or Spanish).

### Interactive Mode (Menu)

```bash
python monitor.py
```

### Continuous Mode

```bash
# Update every 2 seconds (default)
python monitor.py --continuous

# Custom update (e.g., every 5 seconds)
python monitor.py -c 5
```

### Help

```bash
python monitor.py --help
```

## Menu Options

1. **View single summary**: Shows a snapshot of the current system state
2. **Continuous monitoring (2s)**: Updates information every 2 seconds
3. **Continuous monitoring (5s)**: Updates information every 5 seconds
4. **Continuous monitoring (10s)**: Updates information every 10 seconds
5. **View CPU only**: Shows only CPU information
6. **View Memory only**: Shows only memory information
7. **View GPU only**: Shows only GPU information
8. **Exit**: Closes the program

## Monitored Information

### CPU
- Number of physical and logical cores
- Current, minimum and maximum frequency
- Total usage percentage
- Usage percentage per core

### Memory
- Total, available and used RAM memory
- RAM usage percentage
- Total, used and free SWAP memory

### GPU
- GPU name and model
- Load percentage
- GPU memory (total, used, free)
- Temperature

### Processes
- Top 5-10 processes consuming CPU
- CPU and memory usage per process

## Notes

- GPU monitoring requires GPUtil and is mainly compatible with NVIDIA cards
- If you don't have NVIDIA GPU, the program will try to use `nvidia-smi`
- For AMD or Intel GPU, code adaptation is required
- Press `Ctrl+C` to stop continuous monitoring

## Compatibility

- ✅ Linux
- ✅ macOS
- ✅ Windows

## License

System monitoring software - Free use

