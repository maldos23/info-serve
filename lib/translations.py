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
        'menu_option_6': "6. Process Management",
        'select_option': "Select an option (1-7): ",
        'press_enter': "Press Enter to continue...",
        'goodbye': "Goodbye!",
        'invalid_option': "Invalid option. Please select an option from 1 to 7.",
        'error': "Error",
        
        # Help
        'usage': "Usage: python monitor.py [options]",
        'options_header': "Options:",
        'help_continuous': "  --continuous, -c [seconds] : Continuous monitoring (default: 2 seconds)",
        'help_help': "  --help, -h                 : Show this help",
        'help_no_options': "No options: Interactive mode with menu",
        
        # Process Management
        'process_management': "PROCESS MANAGEMENT",
        'menu_option_6': "6. Process Management",
        'process_menu_header': "PROCESS MANAGEMENT MENU",
        'process_option_1': "1. List all processes",
        'process_option_2': "2. Search process by name",
        'process_option_3': "3. View process details",
        'process_option_4': "4. Start/Launch process",
        'process_option_5': "5. Stop process",
        'process_option_6': "6. Kill process (force)",
        'process_option_7': "7. Monitor specific process",
        'process_option_8': "8. Return to main menu",
        'enter_process_name': "Enter process name: ",
        'enter_process_pid': "Enter process PID: ",
        'enter_command': "Enter command to execute: ",
        'process_not_found': "Process not found",
        'process_stopped': "Process stopped successfully",
        'process_killed': "Process killed successfully",
        'process_started': "Process started successfully with PID: {}",
        'error_stopping_process': "Error stopping process: {}",
        'error_starting_process': "Error starting process: {}",
        'no_permission': "No permission to perform this operation",
        'confirm_stop': "Are you sure you want to STOP process {} (PID: {})? (y/n): ",
        'confirm_kill': "Are you sure you want to KILL process {} (PID: {})? (y/n): ",
        'operation_cancelled': "Operation cancelled",
        'process_details': "PROCESS DETAILS",
        'status': "Status",
        'username': "Username",
        'create_time': "Created",
        'num_threads': "Threads",
        'memory_info': "Memory Info",
        'rss': "RSS (Physical Memory)",
        'vms': "VMS (Virtual Memory)",
        'cpu_times': "CPU Times",
        'user_time': "User Time",
        'system_time': "System Time",
        'open_files': "Open Files",
        'connections': "Network Connections",
        'cmdline': "Command Line",
        'monitoring_process': "Monitoring process: {} (PID: {})",
        'press_ctrlc_return': "Press Ctrl+C to return to menu",
        'processes_found': "Processes found: {}",
        'no_processes_found': "No processes found with that name",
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
        'menu_option_6': "6. Gestión de Procesos",
        'select_option': "Selecciona una opción (1-7): ",
        'press_enter': "Presiona Enter para continuar...",
        'goodbye': "¡Hasta luego!",
        'invalid_option': "Opción no válida. Por favor, selecciona una opción del 1 al 7.",
        'error': "Error",
        
        # Help
        'usage': "Uso: python monitor.py [opciones]",
        'options_header': "Opciones:",
        'help_continuous': "  --continuous, -c [segundos] : Monitoreo continuo (default: 2 segundos)",
        'help_help': "  --help, -h                  : Muestra esta ayuda",
        'help_no_options': "Sin opciones: Modo interactivo con menú",
        
        # Process Management
        'process_management': "GESTIÓN DE PROCESOS",
        'menu_option_6': "6. Gestión de Procesos",
        'process_menu_header': "MENÚ DE GESTIÓN DE PROCESOS",
        'process_option_1': "1. Listar todos los procesos",
        'process_option_2': "2. Buscar proceso por nombre",
        'process_option_3': "3. Ver detalles de proceso",
        'process_option_4': "4. Iniciar/Lanzar proceso",
        'process_option_5': "5. Detener proceso",
        'process_option_6': "6. Matar proceso (forzar)",
        'process_option_7': "7. Monitorear proceso específico",
        'process_option_8': "8. Volver al menú principal",
        'enter_process_name': "Ingrese nombre del proceso: ",
        'enter_process_pid': "Ingrese PID del proceso: ",
        'enter_command': "Ingrese comando a ejecutar: ",
        'process_not_found': "Proceso no encontrado",
        'process_stopped': "Proceso detenido exitosamente",
        'process_killed': "Proceso terminado exitosamente",
        'process_started': "Proceso iniciado exitosamente con PID: {}",
        'error_stopping_process': "Error al detener proceso: {}",
        'error_starting_process': "Error al iniciar proceso: {}",
        'no_permission': "No tiene permisos para realizar esta operación",
        'confirm_stop': "¿Está seguro que desea DETENER el proceso {} (PID: {})? (s/n): ",
        'confirm_kill': "¿Está seguro que desea MATAR el proceso {} (PID: {})? (s/n): ",
        'operation_cancelled': "Operación cancelada",
        'process_details': "DETALLES DEL PROCESO",
        'status': "Estado",
        'username': "Usuario",
        'create_time': "Creado",
        'num_threads': "Hilos",
        'memory_info': "Info de Memoria",
        'rss': "RSS (Memoria Física)",
        'vms': "VMS (Memoria Virtual)",
        'cpu_times': "Tiempos de CPU",
        'user_time': "Tiempo Usuario",
        'system_time': "Tiempo Sistema",
        'open_files': "Archivos Abiertos",
        'connections': "Conexiones de Red",
        'cmdline': "Línea de Comando",
        'monitoring_process': "Monitoreando proceso: {} (PID: {})",
        'press_ctrlc_return': "Presiona Ctrl+C para volver al menú",
        'processes_found': "Procesos encontrados: {}",
        'no_processes_found': "No se encontraron procesos con ese nombre",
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
