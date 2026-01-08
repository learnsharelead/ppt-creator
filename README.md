# 🎨 AI-Powered PowerPoint Generator

<p align="center">
  <img src="assets/logo.png" alt="AI PPT Generator" width="200">
</p>

<p align="center">
  <b>Create stunning presentations with AI-powered content, smart emojis, and professional infographics</b>
</p>

<p align="center">
  <a href="#features">Features</a> •
  <a href="#installation">Installation</a> •
  <a href="#usage">Usage</a> •
  <a href="#api-setup">API Setup</a> •
  <a href="#documentation">Documentation</a>
</p>

---

## ✨ Features

### 🤖 AI-Powered Content Generation
- Generate complete presentations from simple prompts
- Smart content structuring with Gemini AI
- Automatic speaker notes generation
- Multiple presentation styles (Professional, Creative, Academic, Business, etc.)

### ✨ Smart Prompt Enhancement
- Transform basic ideas into comprehensive prompts
- Built-in prompt templates for different presentation types
- Before/after prompt comparison
- Save and reuse custom templates

### 🔍 AI Research Assistant
- Automatic topic research with latest facts and statistics
- Trend analysis and expert insights
- Export research reports separately
- Citation generation

### 😊 Advanced Emoji System
- **1000+ categorized emojis**
- Context-aware emoji suggestions
- Smart placement in titles and bullet points
- Customizable intensity (none, minimal, moderate, abundant)
- Emoji themes for different presentation types

### 📊 Infographic Generation
- Professional charts: Bar, Pie, Line, Progress, Timeline
- Data visualization from simple input
- Color scheme optimization
- Export charts as images

### 🎨 Professional Styling
- 8+ presentation styles
- 6+ color schemes
- Customizable themes
- Modern, visually stunning designs

---

## 🚀 Installation

### Prerequisites
- Python 3.9 or higher
- Windows, macOS, or Linux

### Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/ppt-creator.git
   cd ppt-creator
   ```

2. **Run the application (Windows)**
   ```cmd
   run.bat
   ```

   **Or on macOS/Linux:**
   ```bash
   chmod +x run.sh
   ./run.sh
   ```

3. **Manual installation**
   ```bash
   # Create virtual environment
   python -m venv venv
   
   # Activate (Windows)
   venv\Scripts\activate
   
   # Activate (macOS/Linux)
   source venv/bin/activate
   
   # Install dependencies
   pip install -r requirements.txt
   
   # Run
   python main.py
   ```

---

## 🔑 API Setup

This application uses **Google Gemini AI**. You need an API key to use AI features.

### Getting Your API Key

1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the key

### Setting Up the Key

**Option 1: Environment Variable (Recommended)**
```bash
# Windows
set GOOGLE_API_KEY=your-api-key-here

# macOS/Linux
export GOOGLE_API_KEY=your-api-key-here
```

**Option 2: In-App Settings**
1. Launch the application
2. Click "🔑 API Key" in the sidebar
3. Enter your API key
4. Click "Save"

---

## 📖 Usage

### Creating a New Presentation

1. Click "🆕 Create New" in the sidebar
2. Enter your presentation topic
3. Configure options in the right panel:
   - Style (Professional, Creative, Academic, etc.)
   - Number of slides (5-25)
   - Emoji intensity
   - Color scheme
4. Click "🚀 Generate Presentation"
5. Preview and export your PowerPoint!

### Using the Prompt Studio

1. Click "✨ Prompt Studio"
2. Select a template or start custom
3. Fill in the prompt sections
4. Click "🔧 Build Prompt"
5. Use the enhanced prompt to generate presentations

### Research Assistant

1. Click "🔍 Research"
2. Enter a topic to research
3. Select research depth (light, moderate, deep)
4. Click "🔍 Research"
5. Export findings or use in presentations

### Creating Charts

1. Click "📊 Charts"
2. Select chart type
3. Enter your data
4. Click "🎨 Generate Chart"
5. Use in presentations or export

---

## 🎨 Presentation Styles

| Style | Description | Best For |
|-------|-------------|----------|
| Professional | Clean, corporate look | Business meetings |
| Creative | Bold, vibrant design | Marketing, advertising |
| Academic | Traditional, scholarly | Education, research |
| Business | Executive style | Corporate presentations |
| Minimalist | Simple, clean | Modern, focused content |
| Tech | Modern, innovative | Technology, startups |
| Vibrant | Colorful, energetic | Engaging audiences |
| Dark | Sleek dark theme | Evening presentations |

---

## 📊 Color Schemes

- **Corporate Blue**: Professional blue tones
- **Executive Gray**: Sophisticated grays
- **Success Green**: Fresh, growth-focused
- **Innovation Purple**: Creative, innovative
- **Energy Orange**: Dynamic, energetic
- **Tech Dark**: Modern, tech-focused

---

## 🗂️ Project Structure

```
ppt-creator/
├── main.py              # Application entry point
├── run.bat              # Windows launcher
├── run.sh               # Unix launcher
├── requirements.txt     # Python dependencies
├── README.md            # This file
│
├── config/              # Configuration
│   └── settings.py      # App settings
│
├── core/                # Core modules
│   ├── gemini_client.py    # Gemini AI integration
│   ├── ppt_generator.py    # PowerPoint creation
│   ├── prompt_engine.py    # Prompt engineering
│   ├── research_assistant.py   # Research tools
│   ├── emoji_manager.py    # Emoji system
│   ├── infographic_engine.py   # Chart generation
│   └── database.py         # SQLite database
│
├── gui/                 # GUI components
│   ├── main_window.py      # Main application window
│   ├── dialogs.py          # Dialog windows
│   ├── widgets.py          # Custom widgets
│   └── styles.py           # Theming
│
├── data/                # Application data
│   └── ppt_generator.db    # SQLite database
│
├── output/              # Generated presentations
│
├── assets/              # Images and icons
│
└── docs/                # Documentation
```

---

## 🔧 CLI Usage

```bash
# Launch GUI
python main.py

# Generate from command line
python main.py --topic "Machine Learning Basics" --slides 10

# With options
python main.py --topic "Q4 Sales Report" --style business --emoji moderate --output report.pptx

# CLI Help
python main.py --help
```

### CLI Options
| Option | Description | Default |
|--------|-------------|---------|
| `--topic`, `-t` | Presentation topic | Required |
| `--slides`, `-n` | Number of slides | 10 |
| `--style`, `-s` | Presentation style | professional |
| `--emoji`, `-e` | Emoji intensity | moderate |
| `--output`, `-o` | Output file path | Auto-generated |
| `--api-key` | Gemini API key | From environment |

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- [Google Gemini AI](https://ai.google.dev/) for AI capabilities
- [python-pptx](https://python-pptx.readthedocs.io/) for PowerPoint generation
- [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) for the modern GUI
- [Matplotlib](https://matplotlib.org/) for chart generation

---

## 📞 Support

- 📧 Email: support@ppt-creator.com
- 🐛 Issues: [GitHub Issues](https://github.com/yourusername/ppt-creator/issues)
- 📖 Docs: [Documentation](docs/)

---

<p align="center">
  Made with ❤️ by the PPT-Creator Team
</p>
