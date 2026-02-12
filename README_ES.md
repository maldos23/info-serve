# Monitor de Sistema

Programa en Python para monitorear el uso de CPU, memoria RAM y GPU en tiempo real.

## Características

- 📊 Monitoreo de uso de CPU (total y por núcleo)
- 💾 Monitoreo de memoria RAM y SWAP
- 🎮 Monitoreo de GPU (NVIDIA compatible)
- 📈 Visualización con barras de progreso
- 🔄 Modo continuo con actualización automática
- 📋 Lista de procesos que más consumen recursos
- 🎯 Modo interactivo con menú
- 🌐 Soporte multiidioma (Inglés y Español)

## Requisitos

- Python 3.6 o superior
- psutil (para CPU y memoria)
- GPUtil (para GPU NVIDIA)

## Instalación

1. Instala las dependencias:

```bash
pip install -r requirements.txt
```

O instala manualmente:

```bash
pip install psutil GPUtil
```

## Uso

Al ejecutar el programa, se te pedirá que selecciones tu idioma preferido (Inglés o Español).

### Modo Interactivo (Menú)

```bash
python monitor.py
```

### Modo Continuo

```bash
# Actualización cada 2 segundos (por defecto)
python monitor.py --continuous

# Actualización personalizada (ej: cada 5 segundos)
python monitor.py -c 5
```

### Ayuda

```bash
python monitor.py --help
```

## Opciones del Menú

1. **Ver resumen único**: Muestra un snapshot del estado actual del sistema
2. **Monitoreo continuo (2s)**: Actualiza la información cada 2 segundos
3. **Monitoreo continuo (5s)**: Actualiza la información cada 5 segundos
4. **Monitoreo continuo (10s)**: Actualiza la información cada 10 segundos
5. **Ver solo CPU**: Muestra únicamente información de CPU
6. **Ver solo Memoria**: Muestra únicamente información de memoria
7. **Ver solo GPU**: Muestra únicamente información de GPU
8. **Salir**: Cierra el programa

## Información Monitoreada

### CPU
- Número de núcleos físicos y lógicos
- Frecuencia actual, mínima y máxima
- Porcentaje de uso total
- Porcentaje de uso por cada núcleo

### Memoria
- Memoria RAM total, disponible y usada
- Porcentaje de uso de RAM
- Memoria SWAP total, usada y libre

### GPU
- Nombre y modelo de la GPU
- Porcentaje de carga
- Memoria GPU (total, usada, libre)
- Temperatura

### Procesos
- Top 5-10 procesos que más consumen CPU
- Uso de CPU y memoria por proceso

## Notas

- El monitoreo de GPU requiere GPUtil y es compatible principalmente con tarjetas NVIDIA
- Si no tienes GPU NVIDIA, el programa intentará usar `nvidia-smi`
- Para GPU AMD o Intel, se requiere adaptación del código
- Presiona `Ctrl+C` para detener el monitoreo continuo

## Compatibilidad

- ✅ Linux
- ✅ macOS
- ✅ Windows

## Licencia

Software de monitoreo de sistema - Uso libre
