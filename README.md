# Automation Safety Shutdown System (ASSS)

This project implements an automated safety shutdown system for industrial equipment. 
It monitors sensor inputs (temperature, gas, vibration, etc.) and safely shuts down 
the system if unsafe conditions are detected.

## Features
- Real-time sensor monitoring
- Safety thresholds and logic control
- Web dashboard for status and manual override
- Dockerized for easy deployment
- CI/CD setup via GitHub Actions

## Setup
1. Clone the repo
2. Install dependencies: `pip install -r requirements.txt`
3. Run main controller: `python src/main.py`
4. Access dashboard at: `http://localhost:5000`

## Upload to GitHub
```bash
git init
git add .
git commit -m "Initial commit: Automation Safety Shutdown System"
git branch -M main
git remote add origin https://github.com/<your-username>/Automation_Safety_Shutdown_System.git
git push -u origin main
```
