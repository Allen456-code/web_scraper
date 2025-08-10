# Clean Text Web Scraper

This is a simple Python web scraper that fetches all *visible text* from a given webpage, removes HTML, CSS, JavaScript, and comments, and saves the cleaned content to a file while also printing it in the console.

## Features
- Works with *built-in Python modules* (urllib, re) — no extra installs needed.
- Removes:
  - <script> and <style> content
  - <noscript> tags
  - HTML comments
  - All HTML tags
- Saves results to clean_text.txt
- Prints cleaned text in the console

## Requirements
- Python 3.x  
- Internet connection

## How to Run
1. Clone this repository:
   ```bash
   git clone https://github.com/YOUR_USERNAME/web_scraper.git
