# 📚 User Manual - AI PowerPoint Generator

## Table of Contents
1. [Getting Started](#getting-started)
2. [Creating Presentations](#creating-presentations)
3. [Prompt Engineering](#prompt-engineering)
4. [Research Assistant](#research-assistant)
5. [Infographics & Charts](#infographics--charts)
6. [Updating Existing PPTs](#updating-existing-ppts)
7. [Templates](#templates)
8. [Settings & Customization](#settings--customization)
9. [Troubleshooting](#troubleshooting)
10. [Tips & Best Practices](#tips--best-practices)

---

## Getting Started

### First Launch

1. **Run the Application**
   - Double-click `run.bat` (Windows) or run `./run.sh` (Mac/Linux)
   - The application will install dependencies on first run

2. **Set Up Your API Key**
   - Click "🔑 API Key" in the sidebar
   - Enter your Google Gemini API key
   - Click "Save"
   - The status indicator should turn green (🟢)

3. **Explore the Interface**
   - **Left Sidebar**: Navigation to different features
   - **Center Panel**: Main workspace
   - **Right Panel**: Options and settings

---

## Creating Presentations

### Step-by-Step Guide

1. **Click "🆕 Create New"** in the sidebar

2. **Enter Your Topic**
   - Type a description of your presentation
   - Be specific for better results
   - Examples:
     - "Quarterly sales report for Q4 2024 showing revenue growth"
     - "Introduction to machine learning for beginners"
     - "Marketing strategy for product launch"

3. **Configure Options (Right Panel)**
   - **Style**: Choose from 8 presentation styles
   - **Slides**: Adjust slider (5-25 slides)
   - **Emoji Intensity**: None, Minimal, Moderate, or Abundant
   - **Target Audience**: Specify who will see this
   - **Include Research**: Toggle AI research feature
   - **Add Infographics**: Toggle chart suggestions
   - **Color Scheme**: Pick your color palette

4. **Enhance Your Prompt (Optional)**
   - Click "✨ Enhance Prompt"
   - Review the AI-improved version
   - Click "Use Enhanced" to apply

5. **Generate!**
   - Click "🚀 Generate Presentation"
   - Watch the progress indicator
   - Preview slides in the preview area

6. **Access Your File**
   - Find it in the `output` folder
   - Or click the file path shown after generation

### Quick Topic Suggestions

Click any suggestion button to quickly fill in example topics:
- "Quarterly sales report for Q4"
- "Introduction to machine learning"
- "Marketing strategy 2025"
- "Product launch presentation"

---

## Prompt Engineering

### Using the Prompt Studio

The Prompt Studio helps you craft detailed prompts for optimal AI output.

1. **Access**: Click "✨ Prompt Studio" in the sidebar

2. **Select a Template** (optional)
   - Business Pitch
   - Educational Lecture
   - Sales Presentation
   - Technical Presentation
   - Workshop/Training
   - Report/Analysis

3. **Fill in Sections**
   - **Topic/Subject**: Main focus of presentation
   - **Context/Purpose**: Why are you presenting?
   - **Key Points**: List main topics to cover
   - **Special Requirements**: Any specific needs

4. **Build the Prompt**
   - Click "🔧 Build Prompt"
   - Copy or use directly for generation

### Prompt Writing Tips

**Be Specific**
- ❌ "Sales presentation"
- ✅ "Q4 2024 sales performance presentation for the board of directors, highlighting revenue growth, top-performing products, and 2025 projections"

**Include Context**
- Mention your audience
- Specify the tone (formal, casual, technical)
- State the presentation length/time

**Define Output**
- Number of slides
- Types of visuals needed
- Key topics to cover

---

## Research Assistant

### Conducting Research

1. **Access**: Click "🔍 Research" in the sidebar

2. **Enter Your Topic**
   - Type the topic to research
   - Be specific for better results

3. **Select Research Depth**
   - **Light**: Quick overview, main facts
   - **Moderate**: Detailed research, statistics
   - **Deep**: Comprehensive analysis, multiple perspectives

4. **Start Research**
   - Click "🔍 Research"
   - Wait for AI to gather information

5. **Review Results**
   - Executive Summary
   - Key Facts
   - Current Trends
   - Statistics with sources
   - Future Predictions
   - Key Terms

6. **Export Research**
   - Click "📥 Export Research"
   - Opens the export folder
   - Available in Markdown format

### Using Research in Presentations

- Research results can inform your presentation content
- Toggle "Include AI Research" when generating to auto-include
- Copy specific facts/statistics to your prompts

---

## Infographics & Charts

### Creating Charts

1. **Access**: Click "📊 Charts" in the sidebar

2. **Select Chart Type**
   - 📊 Bar Chart - Compare categories
   - 🥧 Pie Chart - Show proportions
   - 📈 Line Chart - Show trends over time
   - 📉 Progress - Show completion status
   - 📅 Timeline - Show events chronologically

3. **Enter Data**
   ```
   # Enter data as Label: Value
   Q1: 25000
   Q2: 32000
   Q3: 28000
   Q4: 41000
   ```

4. **Generate Chart**
   - Click "🎨 Generate Chart"
   - Chart opens in your default image viewer
   - Saved to temp folder for use

### Chart Best Practices

- Use bar charts for comparing categories
- Use pie charts for showing parts of a whole (< 6 items)
- Use line charts for trends over time
- Keep labels short and clear
- Use appropriate color schemes

---

## Updating Existing PPTs

### Enhancing a Presentation

1. **Access**: Click "📂 Update PPT" in the sidebar

2. **Upload File**
   - Click the upload area
   - Select a .pptx file
   - Wait for analysis

3. **Select Enhancements**
   - ✅ Improve titles with emojis
   - ✅ Enhance bullet points
   - ✅ Add speaker notes
   - ⬜ Optimize visual design
   - ⬜ Suggest infographics

4. **Apply Enhancements**
   - Click "✨ Enhance Presentation"
   - Review changes
   - Save enhanced version

---

## Templates

### Using Built-in Templates

1. **Access**: Click "📚 Templates" in the sidebar

2. **Browse Templates**
   - 💼 Business Pitch
   - 🎓 Academic Lecture
   - 📈 Sales Report
   - 🚀 Startup Deck
   - 📊 Quarterly Review
   - 🎯 Project Proposal

3. **Use a Template**
   - Click "Use" on any template
   - You'll be taken to Create New
   - Template settings are applied

### Creating Custom Templates

1. Generate a presentation you like
2. Open Prompt Studio
3. Refine your prompt
4. Click "💾 Save Template"
5. Name and categorize it

---

## Settings & Customization

### Accessing Settings

Click "⚙️ Settings" in the sidebar.

### General Settings

- **Default Style**: Your preferred presentation style
- **Default Slides**: Starting number of slides
- **Auto-save**: Automatically save presentations

### Appearance Settings

- **Theme**: Dark, Light, or System
- **Color Scheme**: Default color palette

### AI Settings

- **Enable Research**: Default research toggle
- **Speaker Notes**: Auto-generate speaker notes
- **Emoji Intensity**: Default emoji level

### API Key Management

- Click "🔑 API Key" to update your key
- Check status indicator for connection

---

## Troubleshooting

### Common Issues

**"API Key Required" Status**
- You haven't set up your API key
- Go to "🔑 API Key" and enter your key
- Get a key from [Google AI Studio](https://makersuite.google.com/app/apikey)

**Generation Fails**
- Check internet connection
- Verify API key is valid
- Try a shorter/simpler prompt

**Application Won't Start**
- Ensure Python 3.9+ is installed
- Run `pip install -r requirements.txt` manually
- Check for error messages in console

**PowerPoint Won't Open**
- Ensure Microsoft Office or compatible viewer is installed
- Check the output folder for the file
- Try opening with LibreOffice

### Getting Help

- Check the [README](README.md)
- Open an issue on GitHub
- Contact support

---

## Tips & Best Practices

### For Better AI Content

1. **Be Detailed**: More context = better output
2. **Specify Audience**: AI tailors content appropriately
3. **Use Templates**: Start with proven structures
4. **Iterate**: Generate, review, refine, regenerate

### For Professional Presentations

1. **Match Style to Audience**: Academic for researchers, Business for executives
2. **Don't Over-Emoji**: "Moderate" works for most cases
3. **Review Content**: Always check AI-generated content for accuracy
4. **Add Personal Touches**: Customize after generation

### For Efficiency

1. **Save Good Prompts**: Reuse what works
2. **Use Quick Suggestions**: Speed up common topics
3. **Enable Research**: Get facts automatically
4. **Batch Similar Topics**: Use same style/settings

### For Presentations That Wow

1. **Start with Research**: Know your topic deeply
2. **Use Infographics**: Data visualizations engage audiences
3. **Tell a Story**: Structure for impact
4. **Practice!**: Know your content before presenting

---

## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl+N` | Create New |
| `Ctrl+O` | Open/Update PPT |
| `Ctrl+G` | Generate |
| `Ctrl+,` | Settings |
| `F1` | Help |

---

## Version History

- **v1.0.0** - Initial release with full feature set

---

*This manual is for AI PowerPoint Generator v1.0.0*
