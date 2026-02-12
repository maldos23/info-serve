#!/usr/bin/env python3
"""
System Monitor - Monitors CPU, Memory and GPU usage
Author: Monitoring System
Date: February 11, 2026
"""

import psutil
import time
import os
import sys
from datetime import datetime
from lib.translations import get_text, TRANSLATIONS

# Global language variable
LANGUAGE = 'en'

# ANSI Color codes
class Colors:
    """ANSI color codes for terminal output"""
    RESET = '\033[0m'
    BOLD = '\033[1m'
    
    # Regular colors
    BLACK = '\033[30m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'
    
    # Bright colors
    BRIGHT_BLACK = '\033[90m'
    BRIGHT_RED = '\033[91m'
    BRIGHT_GREEN = '\033[92m'
    BRIGHT_YELLOW = '\033[93m'
    BRIGHT_BLUE = '\033[94m'
    BRIGHT_MAGENTA = '\033[95m'
    BRIGHT_CYAN = '\033[96m'
    BRIGHT_WHITE = '\033[97m'
    
    # Background colors
    BG_BLACK = '\033[40m'
    BG_RED = '\033[41m'
    BG_GREEN = '\033[42m'
    BG_YELLOW = '\033[43m'
    BG_BLUE = '\033[44m'
    BG_MAGENTA = '\033[45m'
    BG_CYAN = '\033[46m'
    BG_WHITE = '\033[47m'
    
    # Cursor control
    CURSOR_UP = '\033[F'
    CLEAR_LINE = '\033[K'
    SAVE_CURSOR = '\033[s'
    RESTORE_CURSOR = '\033[u'
    HIDE_CURSOR = '\033[?25l'
    SHOW_CURSOR = '\033[?25h'

try:
    import GPUtil
    GPU_AVAILABLE = True
except ImportError:
    GPU_AVAILABLE = False


def clear_screen():
    """Clears the terminal screen"""
    os.system('clear' if os.name != 'nt' else 'cls')


def move_cursor_home():
    """Moves cursor to home position without clearing"""
    print('\033[H', end='', flush=True)


def get_size_format(bytes, suffix="B"):
    """
    Scale bytes to its proper format
    e.g: 1253656 => '1.20MB'
    """
    factor = 1024
    for unit in ["", "K", "M", "G", "T", "P"]:
        if bytes < factor:
            return f"{bytes:.2f}{unit}{suffix}"
        bytes /= factor


def show_cpu_usage():
    """Displays detailed CPU usage information"""
    print(f"{Colors.BRIGHT_GREEN}{Colors.BOLD}{'=' * 50}{Colors.RESET}")
    print(f"{Colors.BRIGHT_GREEN}{Colors.BOLD}{get_text('cpu_info_header', LANGUAGE)}{Colors.RESET}")
    print(f"{Colors.BRIGHT_GREEN}{'=' * 50}{Colors.RESET}")
    
    # Number of cores
    print(f"{Colors.CYAN}{get_text('physical_cores', LANGUAGE)}{Colors.RESET}: {Colors.WHITE}{psutil.cpu_count(logical=False)}{Colors.RESET}")
    print(f"{Colors.CYAN}{get_text('logical_cores', LANGUAGE)}{Colors.RESET}: {Colors.WHITE}{psutil.cpu_count(logical=True)}{Colors.RESET}")
    
    # CPU frequency
    cpu_freq = psutil.cpu_freq()
    if cpu_freq:
        print(f"{Colors.CYAN}{get_text('max_frequency', LANGUAGE)}{Colors.RESET}: {Colors.WHITE}{cpu_freq.max:.2f}MHz{Colors.RESET}")
        print(f"{Colors.CYAN}{get_text('min_frequency', LANGUAGE)}{Colors.RESET}: {Colors.WHITE}{cpu_freq.min:.2f}MHz{Colors.RESET}")
        print(f"{Colors.CYAN}{get_text('current_frequency', LANGUAGE)}{Colors.RESET}: {Colors.WHITE}{cpu_freq.current:.2f}MHz{Colors.RESET}")
    
    # CPU usage
    cpu_usage = psutil.cpu_percent(interval=1)
    usage_color = Colors.GREEN if cpu_usage < 50 else Colors.YELLOW if cpu_usage < 80 else Colors.RED
    print(f"\n{Colors.CYAN}{get_text('total_cpu_usage', LANGUAGE)}{Colors.RESET}: {usage_color}{cpu_usage}%{Colors.RESET}")
    
    # Per-core usage
    print(f"\n{Colors.CYAN}{get_text('per_core_usage', LANGUAGE)}{Colors.RESET}:")
    for i, percentage in enumerate(psutil.cpu_percent(percpu=True, interval=1)):
        bar = create_progress_bar(percentage)
        core_color = Colors.GREEN if percentage < 50 else Colors.YELLOW if percentage < 80 else Colors.RED
        print(f"  {Colors.BRIGHT_CYAN}{get_text('core', LANGUAGE)} {i}{Colors.RESET}: {bar} {core_color}{percentage}%{Colors.RESET}")


def show_memory_usage():
    """Displays detailed memory usage information"""
    print(f"\n{Colors.BRIGHT_BLUE}{Colors.BOLD}{'=' * 50}{Colors.RESET}")
    print(f"{Colors.BRIGHT_BLUE}{Colors.BOLD}{get_text('memory_info_header', LANGUAGE)}{Colors.RESET}")
    print(f"{Colors.BRIGHT_BLUE}{'=' * 50}{Colors.RESET}")
    
    mem = psutil.virtual_memory()
    mem_color = Colors.GREEN if mem.percent < 60 else Colors.YELLOW if mem.percent < 80 else Colors.RED
    
    print(f"{Colors.CYAN}{get_text('total', LANGUAGE)}{Colors.RESET}: {Colors.WHITE}{get_size_format(mem.total)}{Colors.RESET}")
    print(f"{Colors.CYAN}{get_text('available', LANGUAGE)}{Colors.RESET}: {Colors.GREEN}{get_size_format(mem.available)}{Colors.RESET}")
    print(f"{Colors.CYAN}{get_text('used', LANGUAGE)}{Colors.RESET}: {mem_color}{get_size_format(mem.used)}{Colors.RESET}")
    print(f"{Colors.CYAN}{get_text('percentage', LANGUAGE)}{Colors.RESET}: {mem_color}{mem.percent}%{Colors.RESET}")
    
    bar = create_progress_bar(mem.percent)
    print(f"{Colors.CYAN}{get_text('usage', LANGUAGE)}{Colors.RESET}: {bar}")
    
    # Swap
    swap = psutil.swap_memory()
    swap_color = Colors.GREEN if swap.percent < 50 else Colors.YELLOW if swap.percent < 80 else Colors.RED
    print(f"\n{Colors.BRIGHT_BLUE}{get_text('swap_memory', LANGUAGE)}{Colors.RESET}:")
    print(f"{Colors.CYAN}{get_text('total', LANGUAGE)}{Colors.RESET}: {Colors.WHITE}{get_size_format(swap.total)}{Colors.RESET}")
    print(f"{Colors.CYAN}{get_text('used', LANGUAGE)}{Colors.RESET}: {swap_color}{get_size_format(swap.used)}{Colors.RESET}")
    print(f"{Colors.CYAN}{get_text('free', LANGUAGE)}{Colors.RESET}: {Colors.GREEN}{get_size_format(swap.free)}{Colors.RESET}")
    print(f"{Colors.CYAN}{get_text('percentage', LANGUAGE)}{Colors.RESET}: {swap_color}{swap.percent}%{Colors.RESET}")


def show_gpu_usage():
    """Displays detailed GPU usage information"""
    print(f"\n{Colors.BRIGHT_MAGENTA}{Colors.BOLD}{'=' * 50}{Colors.RESET}")
    print(f"{Colors.BRIGHT_MAGENTA}{Colors.BOLD}{get_text('gpu_info_header', LANGUAGE)}{Colors.RESET}")
    print(f"{Colors.BRIGHT_MAGENTA}{'=' * 50}{Colors.RESET}")
    
    if not GPU_AVAILABLE:
        print(f"{Colors.YELLOW}{get_text('gputil_not_available', LANGUAGE)}{Colors.RESET}")
        try:
            import subprocess
            result = subprocess.run(['nvidia-smi'], capture_output=True, text=True)
            if result.returncode == 0:
                print(result.stdout)
            else:
                print(f"{Colors.RED}{get_text('no_nvidia_info', LANGUAGE)}{Colors.RESET}")
                print(f"{Colors.YELLOW}{get_text('install_nvidia_drivers', LANGUAGE)}{Colors.RESET}")
        except FileNotFoundError:
            print(f"{Colors.YELLOW}{get_text('nvidia_smi_not_found', LANGUAGE)}{Colors.RESET}")
            print(f"{Colors.YELLOW}{get_text('install_cuda', LANGUAGE)}{Colors.RESET}")
            print(f"{Colors.YELLOW}{get_text('amd_intel_adaptation', LANGUAGE)}{Colors.RESET}")
        return
    
    try:
        gpus = GPUtil.getGPUs()
        if not gpus:
            print(f"{Colors.YELLOW}{get_text('no_gpus_detected', LANGUAGE)}{Colors.RESET}")
            return
        
        for i, gpu in enumerate(gpus):
            print(f"\n{Colors.BRIGHT_MAGENTA}{get_text('gpu', LANGUAGE)} {i}{Colors.RESET}: {Colors.WHITE}{gpu.name}{Colors.RESET}")
            print(f"{Colors.CYAN}{get_text('id', LANGUAGE)}{Colors.RESET}: {Colors.WHITE}{gpu.id}{Colors.RESET}")
            print(f"{Colors.CYAN}{get_text('uuid', LANGUAGE)}{Colors.RESET}: {Colors.WHITE}{gpu.uuid}{Colors.RESET}")
            print(f"{Colors.CYAN}{get_text('driver', LANGUAGE)}{Colors.RESET}: {Colors.WHITE}{gpu.driver}{Colors.RESET}")
            
            # GPU load
            load_bar = create_progress_bar(gpu.load * 100)
            load_color = Colors.GREEN if gpu.load * 100 < 50 else Colors.YELLOW if gpu.load * 100 < 80 else Colors.RED
            print(f"{Colors.CYAN}{get_text('load', LANGUAGE)}{Colors.RESET}: {load_bar} {load_color}{gpu.load * 100:.1f}%{Colors.RESET}")
            
            # GPU memory
            print(f"\n{Colors.BRIGHT_MAGENTA}{get_text('gpu_memory', LANGUAGE)}{Colors.RESET}:")
            mem_percentage = (gpu.memoryUsed / gpu.memoryTotal * 100) if gpu.memoryTotal > 0 else 0
            mem_color = Colors.GREEN if mem_percentage < 60 else Colors.YELLOW if mem_percentage < 80 else Colors.RED
            
            print(f"  {Colors.CYAN}{get_text('total', LANGUAGE)}{Colors.RESET}: {Colors.WHITE}{gpu.memoryTotal}MB{Colors.RESET}")
            print(f"  {Colors.CYAN}{get_text('used', LANGUAGE)}{Colors.RESET}: {mem_color}{gpu.memoryUsed}MB{Colors.RESET}")
            print(f"  {Colors.CYAN}{get_text('free', LANGUAGE)}{Colors.RESET}: {Colors.GREEN}{gpu.memoryFree}MB{Colors.RESET}")
            mem_bar = create_progress_bar(mem_percentage)
            print(f"  {Colors.CYAN}{get_text('usage', LANGUAGE)}{Colors.RESET}: {mem_bar} {mem_color}{mem_percentage:.1f}%{Colors.RESET}")
            
            # Temperature
            temp_color = Colors.GREEN if gpu.temperature < 60 else Colors.YELLOW if gpu.temperature < 80 else Colors.RED
            print(f"\n{Colors.CYAN}{get_text('temperature', LANGUAGE)}{Colors.RESET}: {temp_color}{gpu.temperature}°C{Colors.RESET}")
            
    except Exception as e:
        print(f"{Colors.RED}{get_text('error_gpu_info', LANGUAGE)}: {e}{Colors.RESET}")


def create_progress_bar(percentage, length=30):
    """Creates a visual progress bar with colors"""
    filled = int(length * percentage / 100)
    empty = length - filled
    
    # Color based on percentage
    if percentage < 50:
        color = Colors.GREEN
    elif percentage < 80:
        color = Colors.YELLOW
    else:
        color = Colors.RED
    
    bar = color + '█' * filled + Colors.BRIGHT_BLACK + '░' * empty + Colors.RESET
    return f"[{bar}]"


def show_top_processes(n=10):
    """Shows the top N processes consuming resources"""
    print(f"\n{Colors.BRIGHT_YELLOW}{Colors.BOLD}{'=' * 50}{Colors.RESET}")
    print(f"{Colors.BRIGHT_YELLOW}{Colors.BOLD}{get_text('top_processes', LANGUAGE, n)}{Colors.RESET}")
    print(f"{Colors.BRIGHT_YELLOW}{'=' * 50}{Colors.RESET}")
    
    # Get all processes
    processes = []
    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
        try:
            processes.append(proc.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass
    
    # Sort by CPU usage
    sorted_processes = sorted(processes, key=lambda x: x['cpu_percent'] or 0, reverse=True)
    
    pid_text = get_text('pid', LANGUAGE)
    name_text = get_text('name', LANGUAGE)
    cpu_text = get_text('cpu_percent', LANGUAGE)
    mem_text = get_text('mem_percent', LANGUAGE)
    print(f"{Colors.CYAN}{pid_text:<8} {name_text:<30} {cpu_text:<10} {mem_text:<10}{Colors.RESET}")
    print(f"{Colors.BRIGHT_BLACK}{'-' * 60}{Colors.RESET}")
    
    for proc in sorted_processes[:n]:
        pid = proc['pid']
        name = proc['name'][:28] if proc['name'] else 'N/A'
        cpu = proc['cpu_percent'] or 0
        mem = proc['memory_percent'] or 0
        
        cpu_color = Colors.GREEN if cpu < 30 else Colors.YELLOW if cpu < 60 else Colors.RED
        mem_color = Colors.GREEN if mem < 30 else Colors.YELLOW if mem < 60 else Colors.RED
        
        print(f"{Colors.WHITE}{pid:<8}{Colors.RESET} {Colors.BRIGHT_WHITE}{name:<30}{Colors.RESET} {cpu_color}{cpu:<10.2f}{Colors.RESET} {mem_color}{mem:<10.2f}{Colors.RESET}")





def show_single_summary():
    """Shows a single system summary without looping"""
    clear_screen()
    print(f"{Colors.BOLD}{Colors.BRIGHT_WHITE}{get_text('system_monitor', LANGUAGE)} - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}{Colors.RESET}\n")
    
    show_cpu_usage()
    show_memory_usage()
    show_gpu_usage()
    show_top_processes(10)


def show_menu():
    """Shows the main menu"""
    print(f"\n{Colors.BOLD}{Colors.BRIGHT_CYAN}{'=' * 50}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BRIGHT_CYAN}{get_text('menu_header', LANGUAGE)}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BRIGHT_CYAN}{'=' * 50}{Colors.RESET}")
    print(f"{Colors.WHITE}{get_text('menu_option_1', LANGUAGE)}{Colors.RESET}")
    print(f"{Colors.WHITE}{get_text('menu_option_2', LANGUAGE)}{Colors.RESET}")
    print(f"{Colors.WHITE}{get_text('menu_option_3', LANGUAGE)}{Colors.RESET}")
    print(f"{Colors.WHITE}{get_text('menu_option_4', LANGUAGE)}{Colors.RESET}")
    print(f"{Colors.WHITE}{get_text('menu_option_5', LANGUAGE)}{Colors.RESET}")
    print(f"{Colors.WHITE}{get_text('menu_option_6', LANGUAGE)}{Colors.RESET}")
    print(f"{Colors.WHITE}{get_text('menu_option_7', LANGUAGE)}{Colors.RESET}")
    print(f"{Colors.WHITE}{get_text('menu_option_8', LANGUAGE)}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BRIGHT_CYAN}{'=' * 50}{Colors.RESET}")


def select_language():
    """Prompt user to select language"""
    global LANGUAGE
    clear_screen()
    print(f"\n{Colors.BOLD}{Colors.BRIGHT_CYAN}{'=' * 50}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BRIGHT_WHITE}{get_text('select_language', LANGUAGE)}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BRIGHT_CYAN}{'=' * 50}{Colors.RESET}")
    print(f"{Colors.WHITE}{get_text('option_english', LANGUAGE)}{Colors.RESET}")
    print(f"{Colors.WHITE}{get_text('option_spanish', LANGUAGE)}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BRIGHT_CYAN}{'=' * 50}{Colors.RESET}")
    
    try:
        choice = input(f"\n{Colors.BRIGHT_YELLOW}{get_text('language_prompt', LANGUAGE)}{Colors.RESET}").strip()
        if choice == '1':
            LANGUAGE = 'en'
        elif choice == '2':
            LANGUAGE = 'es'
        else:
            print(f"{Colors.YELLOW}{get_text('invalid_language', LANGUAGE)}{Colors.RESET}")
            LANGUAGE = 'en'
    except:
        LANGUAGE = 'en'
    
    # Print GPUtil warning with selected language
    if not GPU_AVAILABLE:
        print(f"\n{Colors.YELLOW}{get_text('gputil_not_installed', LANGUAGE)}{Colors.RESET}")
        print(f"{Colors.CYAN}{get_text('gputil_install_command', LANGUAGE)}{Colors.RESET}")
        time.sleep(2)


def main():
    """Main function"""
    global LANGUAGE
    
    # Select language first
    select_language()
    
    if len(sys.argv) > 1:
        if sys.argv[1] == '--help' or sys.argv[1] == '-h':
            print(f"{Colors.BRIGHT_CYAN}{get_text('usage', LANGUAGE)}{Colors.RESET}")
            print(f"\n{Colors.CYAN}{get_text('options_header', LANGUAGE)}{Colors.RESET}")
            print(f"{Colors.WHITE}{get_text('help_help', LANGUAGE)}{Colors.RESET}")
            print(f"\n{Colors.CYAN}{get_text('help_no_options', LANGUAGE)}{Colors.RESET}")
            sys.exit(0)
    
    while True:
        show_menu()
        try:
            option = input(f"\n{Colors.BRIGHT_YELLOW}{get_text('select_option', LANGUAGE)}{Colors.RESET}").strip()
            
            if option == '1':
                show_single_summary()
                input(f"\n{Colors.BRIGHT_YELLOW}{get_text('press_enter', LANGUAGE)}{Colors.RESET}")
            elif option == '2':
                clear_screen()
                show_cpu_usage()
                input(f"\n{Colors.BRIGHT_YELLOW}{get_text('press_enter', LANGUAGE)}{Colors.RESET}")
            elif option == '3':
                clear_screen()
                show_memory_usage()
                input(f"\n{Colors.BRIGHT_YELLOW}{get_text('press_enter', LANGUAGE)}{Colors.RESET}")
            elif option == '4':
                clear_screen()
                show_gpu_usage()
                input(f"\n{Colors.BRIGHT_YELLOW}{get_text('press_enter', LANGUAGE)}{Colors.RESET}")
            elif option == '5':
                print(f"\n{Colors.BRIGHT_GREEN}{get_text('goodbye', LANGUAGE)}{Colors.RESET}")
                sys.exit(0)
            else:
                print(f"\n{Colors.RED}{get_text('invalid_option', LANGUAGE)}{Colors.RESET}")
                time.sleep(2)
                
        except KeyboardInterrupt:
            print(f"\n\n{Colors.BRIGHT_GREEN}{get_text('goodbye', LANGUAGE)}{Colors.RESET}")
            sys.exit(0)
        except Exception as e:
            print(f"\n{Colors.RED}{get_text('error', LANGUAGE)}: {e}{Colors.RESET}")
            time.sleep(2)


if __name__ == "__main__":
    main()
