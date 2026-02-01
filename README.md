# 🤖 Verónica - Asistente de Inteligencia Artificial por Voz

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12+-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Platform-Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white" alt="Windows">
  <img src="https://img.shields.io/badge/AI-Voice%20Assistant-FF6B6B?style=for-the-badge&logo=openai&logoColor=white" alt="AI">
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License">
</p>

<p align="center">
  <b>🎙️ Asistente virtual inteligente con reconocimiento de voz en español</b><br>
  <i>Controlado por wake word "Verónica" - 100% Offline</i>
</p>

---

## ✨ Características Principales

| Característica | Descripción |
|----------------|-------------|
| 🎙️ **Reconocimiento de Voz** | Procesamiento en tiempo real con Vosk (offline) |
| 🗣️ **Síntesis de Voz** | Respuestas habladas naturales en español |
| 🔊 **Wake Word** | Activación por voz diciendo "Verónica" |
| 🔍 **Búsqueda Inteligente** | Responde preguntas buscando en internet |
| 💻 **Control del Sistema** | Abre/cierra apps, controla volumen, apaga PC |
| 🌐 **Navegación Web** | Abre sitios web y realiza búsquedas |
| 📱 **100% Offline** | El reconocimiento de voz funciona sin internet |

---

## 🚀 Instalación Rápida

### Requisitos
- ✅ Python 3.12+
- ✅ Windows 10/11
- ✅ Micrófono

### Pasos

```bash
# 1. Clonar el repositorio
git clone https://github.com/TU_USUARIO/Veronica-inteligencia-artificial.git
cd Veronica-inteligencia-artificial

# 2. Crear entorno virtual
python -m venv .venv
.venv\Scripts\activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Descargar modelo de voz español (Vosk)
# https://alphacephei.com/vosk/models → vosk-model-small-es-0.42
# Extraer en la carpeta del proyecto
```

---

## 🎯 Uso

```bash
# Activar entorno e iniciar
.venv\Scripts\activate
python -m jarvis_core.main
```

Di **"Verónica"** seguido de tu comando:

```
🗣️ "Verónica, abre Spotify"
🗣️ "Verónica, qué hora es"
🗣️ "Verónica, sube el volumen"
🗣️ "Verónica, qué es la inteligencia artificial"
🗣️ "Verónica, apaga el equipo"
```

---

## 🎤 Comandos Disponibles

### 🖥️ Aplicaciones
```
• Abre/cierra: Spotify, Chrome, VS Code, Word, Excel, Discord, Steam, WhatsApp...
• "Abre el navegador", "Cierra todo"
```

### 🔊 Audio y Multimedia
```
• Subir/bajar volumen • Silenciar • Play/Pausa • Siguiente/Anterior
```

### ⚙️ Sistema
```
• Apagar • Reiniciar • Suspender • Bloquear pantalla • Cerrar sesión
```

### 🌐 Web
```
• YouTube, Google, Gmail, GitHub, Netflix, ChatGPT...
• "Busca en Google [término]"
```

### 🧠 Inteligencia Artificial
```
• "Qué es..." • "Quién fue..." • "Cómo funciona..."
• Responde preguntas buscando en internet automáticamente
```

### 💬 Conversación
```
• Hola • Gracias • Adiós • Ayuda • Qué puedes hacer
```

---

## 📁 Arquitectura

```
Veronica-inteligencia-artificial/
├── 🧠 jarvis_core/
│   ├── main.py           # Bucle principal
│   ├── config.py         # Configuración
│   └── logger.py         # Sistema de logs
├── 🔧 modules/
│   ├── wake_word.py      # Detección "Verónica"
│   ├── stt_local.py      # Speech-to-Text (Vosk)
│   ├── tts_local.py      # Text-to-Speech (SAPI)
│   ├── ia_api.py         # Intérprete IA (200+ comandos)
│   ├── app_manager.py    # Gestión de aplicaciones
│   ├── system_control.py # Control del sistema
│   └── web_manager.py    # Navegación web
├── 🎙️ vosk-model-es/      # Modelo de voz español
├── 📋 logs/               # Registros
└── 📦 requirements.txt
```

---

## 🛠️ Stack Tecnológico

| Tecnología | Propósito |
|------------|-----------|
| **Vosk** | Reconocimiento de voz offline |
| **SAPI (win32com)** | Síntesis de voz Windows |
| **sounddevice** | Captura de audio en tiempo real |
| **DuckDuckGo API** | Motor de búsqueda para respuestas |
| **pycaw** | Control de volumen del sistema |

---

## 🔒 Seguridad

- ✅ Lista blanca de acciones permitidas
- ✅ Confirmación para acciones críticas (apagar, reiniciar)
- ✅ Logs detallados de todas las operaciones
- ✅ Sin envío de datos a servidores externos (offline)

---

## 🤝 Contribuir

1. Fork el repositorio
2. Crea tu rama: `git checkout -b feature/mi-mejora`
3. Commit: `git commit -m 'Añadir mejora'`
4. Push: `git push origin feature/mi-mejora`
5. Abre un Pull Request

---

## 📝 Licencia

MIT License - Libre para uso personal y comercial.

---

<p align="center">
  <b>⭐ Dale una estrella si te gusta este proyecto ⭐</b>
</p>

<p align="center">
  <i>Desarrollado con ❤️ en Python</i>
</p>
