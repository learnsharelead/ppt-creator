---
description: How to run and develop the AI PowerPoint Generator web application
---

# Running the AI PowerPoint Generator Web App

## Quick Start

### Windows
```bash
# turbo-all
run_web.bat
```

### macOS/Linux
```bash
# turbo-all
chmod +x run_web.sh
./run_web.sh
```

## Manual Setup

### 1. Create Virtual Environment
```bash
python -m venv venv
```

### 2. Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Set API Key

Create a `.env` file in the project root:
```
GOOGLE_API_KEY=your-api-key-here
```

Or set it in the web interface Settings page.

### 5. Run the App
```bash
# turbo
streamlit run web_app.py
```

## Development

### Running in Development Mode
```bash
# turbo
streamlit run web_app.py --server.runOnSave true
```

### Accessing the App
The app will automatically open in your default browser at:
```
http://localhost:8501
```

### Project Structure
```
web_app.py              # Main Streamlit application
web_pages/              # Individual page modules
├── __init__.py
├── create_page.py      # Create new PPT page
├── update_page.py      # Update existing PPT page
├── prompt_page.py      # Prompt engineering studio
├── research_page.py    # AI research assistant
├── charts_page.py      # Charts and infographics
├── templates_page.py   # Templates library
└── settings_page.py    # Settings and configuration
```

## Features

### 🎨 Create New Presentations
- Generate complete presentations from prompts
- Choose from 8+ styles and 6+ color schemes
- Customize emoji intensity and slide count
- AI-powered content generation

### 🔄 Update Existing PPTs
- Upload and enhance existing presentations
- AI-powered design improvements
- Smart emoji additions
- Color scheme optimization

### 🎯 Prompt Studio
- Professional prompt templates
- Build custom prompts
- Enhance basic ideas into comprehensive prompts

### 🔍 Research Assistant
- AI-powered topic research
- Latest facts and statistics
- Trend analysis
- Export research reports

### 📊 Charts & Infographics
- Create professional charts
- Multiple chart types (bar, pie, line, etc.)
- Customizable colors and styles

### 📚 Templates Library
- Pre-built professional templates
- Industry-specific designs
- Create custom templates

## Troubleshooting

### Port Already in Use
If port 8501 is already in use:
```bash
streamlit run web_app.py --server.port 8502
```

### API Key Issues
1. Ensure your API key is valid
2. Check the `.env` file or set it in Settings
3. Get a new key from: https://makersuite.google.com/app/apikey

### Module Import Errors
```bash
pip install -r requirements.txt --upgrade
```

### Clear Cache
```bash
streamlit cache clear
```

## Deployment

### Deploy to Streamlit Cloud
1. Push code to GitHub
2. Go to https://share.streamlit.io
3. Connect your repository
4. Set `web_app.py` as the main file
5. Add `GOOGLE_API_KEY` to secrets

### Deploy to Other Platforms
The app can be deployed to:
- Heroku
- AWS
- Google Cloud
- Azure
- Any platform supporting Python web apps

## Tips

- Use the sidebar for quick navigation
- Save your API key in Settings for persistent access
- Explore templates for quick starts
- Use the Research Assistant for data-driven presentations
- Customize default preferences in Settings
