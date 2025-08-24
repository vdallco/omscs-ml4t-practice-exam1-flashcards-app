# ML4T Practice Exam Flashcards

A simple web-based flashcard application for studying ML4T (Machine Learning for Trading) practice exam questions.

**Live Application**: https://ml4t-practice-exam1.pages.dev/

## Overview

This application converts PDF-based practice questions into an interactive flashcard format for better studying. It tracks your performance including correct/incorrect answers, current streak, and best streak per session.

## Files

- `index.html` - Main flashcard application
- `questions.json` - Extracted questions in JSON format
- `pdf_parser.py` - Python script to extract questions from PDF

## Usage

### Converting PDF to JSON

1. Install required dependency: `pip install PyPDF2`
2. Place your PDF file in the same directory as `pdf_parser.py`
3. Update the `pdf_path` variable in the script to match your PDF filename
4. Run: `python pdf_parser.py`
5. This generates `questions.json`

### Running the Application

1. Place both `index.html` and `questions.json` in the same directory
2. Open `index.html` in any modern web browser
3. Questions load automatically and you can start practicing

The application works entirely client-side with no server required.

## Features

- Random question selection
- Real-time performance tracking
- Visual feedback for correct/incorrect answers
- Session-based statistics (not persistent)
- Responsive design for desktop and mobile

## Hosting

Can be deployed to any static hosting service like Cloudflare Pages, Netlify, or GitHub Pages.

---

**IMPORTANT DISCLAIMER**: The practice questions used in this application are sourced from https://lucylabs.gatech.edu/ml4t/wp-content/uploads/2020/05/Participation-exam-Qs.pdf which is over 5 years old (from 2020). The ML4T course content, curriculum, and exam format have likely been significantly updated since then. These questions should be used only as supplementary study material and may not reflect current course content or exam structure. Always refer to current course materials and official resources for up-to-date information.