"""
Translations module for System Monitor
Contains all text strings in English and Spanish
"""

TRANSLATIONS = {
    'en': {
        # Initial setup
        'gputil_not_installed': "Warning: GPUtil is not installed. GPU information not available.",
        'gputil_install_command': "Install with: pip install gputil",
        'select_language': "Select language / Seleccione idioma:",
        'option_english': "1. English",
        'option_spanish': "2. Español",
        'language_prompt': "Enter your choice (1-2): ",
        'invalid_language': "Invalid option. Using English by default.",
        
        # CPU Information
        'cpu_info_header': "CPU INFORMATION",
        'physical_cores': "Physical cores",
        'logical_cores': "Logical cores",
        'max_frequency': "Max frequency",
        'min_frequency': "Min frequency",
        'current_frequency': "Current frequency",
        'total_cpu_usage': "Total CPU usage",
        'per_core_usage': "Per-core usage",
        'core': "Core",
        
        # Memory Information
        'memory_info_header': "RAM MEMORY INFORMATION",
        'total': "Total",
        'available': "Available",
        'used': "Used",
        'percentage': "Percentage",
        'usage': "Usage",
        'swap_memory': "SWAP Memory",
        'free': "Free",
        
        # GPU Information
        'gpu_info_header': "GPU INFORMATION",
        'gputil_not_available': "GPUtil is not available. Trying nvidia-smi...",
        'no_nvidia_info': "Could not get NVIDIA GPU information",
        'install_nvidia_drivers': "Make sure you have NVIDIA drivers installed",
        'nvidia_smi_not_found': "nvidia-smi not found.",
        'install_cuda': "If you have NVIDIA GPU, install CUDA drivers",
        'amd_intel_adaptation': "If you have AMD or Intel GPU, this program requires adaptation",
        'no_gpus_detected': "No compatible GPUs detected",
        'gpu': "GPU",
        'id': "ID",
        'uuid': "UUID",
        'driver': "Driver",
        'load': "Load",
        'gpu_memory': "GPU Memory",
        'temperature': "Temperature",
        'error_gpu_info': "Error getting GPU information",
        
        # Process Information
        'top_processes': "TOP {} PROCESSES BY CPU USAGE",
        'pid': "PID",
        'name': "Name",
        'cpu_percent': "CPU %",
        'mem_percent': "MEM %",
        
        # Monitor
        'starting_monitor': "Starting system monitor...",
        'updating_every': "Updating every {} seconds",
        'press_ctrlc_stop': "Press Ctrl+C to stop",
        'system_monitor': "SYSTEM MONITOR",
        'monitoring_stopped': "Monitoring stopped by user",
        
        # Menu
        'menu_header': "SYSTEM MONITOR",
        'menu_option_1': "1. View system summary",
        'menu_option_2': "2. View CPU only",
        'menu_option_3': "3. View Memory only",
        'menu_option_4': "4. View GPU only",
        'menu_option_5': "5. Exit",
        'select_option': "Select an option (1-5): ",
        'press_enter': "Press Enter to continue...",
        'goodbye': "Goodbye!",
        'invalid_option': "Invalid option. Please select an option from 1 to 5.",
        'error': "Error",
        
        # Help
        'usage': "Usage: python monitor.py [options]",
        'options_header': "Options:",
        'help_continuous': "  --continuous, -c [seconds] : Continuous monitoring (default: 2 seconds)",
        'help_help': "  --help, -h                 : Show this help",
        'help_no_options': "No options: Interactive mode with menu",
    },
    'es': {
        # Initial setup
        'gputil_not_installed': "Advertencia: GPUtil no está instalado. Información de GPU no disponible.",
        'gputil_install_command': "Instala con: pip install gputil",
        'select_language': "Select language / Seleccione idioma:",
        'option_english': "1. English",
        'option_spanish': "2. Español",
        'language_prompt': "Ingrese su opción (1-2): ",
        'invalid_language': "Opción inválida. Usando español por defecto.",
        
        # CPU Information
        'cpu_info_header': "INFORMACIÓN DE CPU",
        'physical_cores': "Núcleos físicos",
        'logical_cores': "Núcleos lógicos",
        'max_frequency': "Frecuencia máxima",
        'min_frequency': "Frecuencia mínima",
        'current_frequency': "Frecuencia actual",
        'total_cpu_usage': "Uso total de CPU",
        'per_core_usage': "Uso por núcleo",
        'core': "Núcleo",
        
        # Memory Information
        'memory_info_header': "INFORMACIÓN DE MEMORIA RAM",
        'total': "Total",
        'available': "Disponible",
        'used': "Usado",
        'percentage': "Porcentaje",
        'usage': "Uso",
        'swap_memory': "Memoria SWAP",
        'free': "Libre",
        
        # GPU Information
        'gpu_info_header': "INFORMACIÓN DE GPU",
        'gputil_not_available': "GPUtil no está disponible. Intentando nvidia-smi...",
        'no_nvidia_info': "No se pudo obtener información de GPU NVIDIA",
        'install_nvidia_drivers': "Asegúrate de tener drivers NVIDIA instalados",
        'nvidia_smi_not_found': "nvidia-smi no encontrado.",
        'install_cuda': "Si tienes GPU NVIDIA, instala los drivers CUDA",
        'amd_intel_adaptation': "Si tienes GPU AMD o Intel, este programa requiere adaptación",
        'no_gpus_detected': "No se detectaron GPUs compatibles",
        'gpu': "GPU",
        'id': "ID",
        'uuid': "UUID",
        'driver': "Driver",
        'load': "Carga",
        'gpu_memory': "Memoria GPU",
        'temperature': "Temperatura",
        'error_gpu_info': "Error al obtener información de GPU",
        
        # Process Information
        'top_processes': "TOP {} PROCESOS POR USO DE CPU",
        'pid': "PID",
        'name': "Nombre",
        'cpu_percent': "CPU %",
        'mem_percent': "MEM %",
        
        # Monitor
        'starting_monitor': "Iniciando monitor de sistema...",
        'updating_every': "Actualizando cada {} segundos",
        'press_ctrlc_stop': "Presiona Ctrl+C para detener",
        'system_monitor': "MONITOR DE SISTEMA",
        'monitoring_stopped': "Monitoreo detenido por el usuario",
        
        # Menu
        'menu_header': "MONITOR DE SISTEMA",
        'menu_option_1': "1. Ver resumen del sistema",
        'menu_option_2': "2. Ver solo CPU",
        'menu_option_3': "3. Ver solo Memoria",
        'menu_option_4': "4. Ver solo GPU",
        'menu_option_5': "5. Salir",
        'select_option': "Selecciona una opción (1-5): ",
        'press_enter': "Presiona Enter para continuar...",
        'goodbye': "¡Hasta luego!",
        'invalid_option': "Opción no válida. Por favor, selecciona una opción del 1 al 5.",
        'error': "Error",
        
        # Help
        'usage': "Uso: python monitor.py [opciones]",
        'options_header': "Opciones:",
        'help_continuous': "  --continuous, -c [segundos] : Monitoreo continuo (default: 2 segundos)",
        'help_help': "  --help, -h                  : Muestra esta ayuda",
        'help_no_options': "Sin opciones: Modo interactivo con menú",
    }
}


def get_text(key, lang='en', *args):
    """
    Get translated text for a given key
    
    Args:
        key: Translation key
        lang: Language code ('en' or 'es')
        *args: Optional arguments for string formatting
    
    Returns:
        Translated string
    """
    text = TRANSLATIONS.get(lang, TRANSLATIONS['en']).get(key, key)
    if args:
        return text.format(*args)
    return text
