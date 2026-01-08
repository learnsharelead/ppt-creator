# 🧪 PPT-Creator Testing Guide

This guide will help you verify that all new features are working correctly.

## 1. ✅ System Health Check
First, ensure that the application is running without errors.
1. Look at the terminal where `run_web.bat` is running.
2. Ensure there are no crashing errors.
3. Open your browser to `http://localhost:8501`.

## 2. 📥 Test Document Import
**Goal:** Convert a text file into a presentation structure.
1. **Create a test file**:
   - Create a file named `test_content.txt` on your desktop.
   - Add this content:
     ```
     # Future of AI
     ## Introduction
     AI is changing the world.
     ## Benefits
     - Efficiency
     - Creativity
     ## Risks
     - Privacy
     - Job displacement
     ```
2. **Go to "Import" Page**: Click **📥 Import** in the sidebar.
3. **Select "Document" Tab**.
4. **Upload File**: Drag & drop `test_content.txt`.
5. **Config & Convert**:
   - Set slides to **5**.
   - Style: **Tech**.
   - Click **🚀 Convert to Presentation**.
6. **Verify**:
   - Check if a "Preview" section appears with "Future of AI".
   - Click **✨ Generate Presentation**.
   - You should be redirected to the **Create** page with the content pre-filled.

## 3. 🌐 Test Multi-Language
**Goal:** Create a presentation in Spanish.
1. Go to **🌐 Languages**.
2. **Tab:** "Create in Language".
3. **Select Language:** "Spanish (Español)".
4. **Topic:** "Coffee Culture".
5. **Click** "🚀 Generate Presentation".
6. **Verify**:
   - The preview should show Spanish titles (e.g., "Cultura del Café").
   - Click **✨ Create PowerPoint** to load it into the main creator.

## 4. 🎤 Test Audio Narration
**Goal:** Generate voiceovers for slides.
1. **Pre-requisite:** You must have a presentation generated (from previous steps).
2. Go to **🎤 Audio**.
3. **Voice Settings**:
   - Voice Style: "Friendly Male".
   - Language: "Spanish" (if you kept the previous presentation) or "English".
4. **Review Scripts**: Expand "Slide 1" to see the generated script.
5. **Generate**:
   - Select "System TTS (Offline)" (faster for testing).
   - Click **🎤 Generate All Audio**.
6. **Verify**:
   - "✅ Generated X audio files!" message appears.
   - Download buttons appear for each slide.
   - Click one to listen.

## 5. 📊 Test Charts
**Goal:** Create and download a pie chart.
1. Go to **📊 Charts**.
2. **Select Type:** Click the **Pie Chart** icon (🥧).
3. **Configure**:
   - Title: "My Budget".
   - Color Scheme: "Pastel".
4. **Data**:
   - Slice 1: "Rent", Value: 50
   - Slice 2: "Food", Value: 30
   - Slice 3: "Savings", Value: 20
5. **Click** "🎨 Generate Pie Chart".
6. **Verify**:
   - A beautiful pie chart appears.
   - Click **📥 Download Chart** to save `pie_chart.png`.

## 6. 🖼️ Test Template Preview
**Goal:** Check the new preview modal.
1. Go to **📚 Templates**.
2. Click **👁️ Preview** on any template (e.g., "Corporate Pitch").
3. **Verify**:
   - A large, colorful preview card appears at the top of the page.
   - It shows the style and color details.
   - Click **❌ Close Preview** to dismiss it.
