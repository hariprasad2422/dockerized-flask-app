# 🐳 Dockerized System Info API

## 📌 Project Overview

This project demonstrates how to build and run a Docker container directly from an application without using Nginx. It exposes a REST API that returns system and container information.

---

## 🧱 Architecture

User → Docker Container → Flask API → System Info Response

---

## ⚙️ Technologies Used

- Python  
- Flask  
- Docker  

---

## 🚀 Features

- Displays container hostname  
- Shows OS and platform details  
- Environment-based configuration  
- Health check endpoint  

---

## 🚀 Run the Project

### Build Image

```bash
docker build -t system-info-app .

### Run Container

```bash
docker run -d -p 5000:5000 system-info-app

### Access API

```bash
http://localhost:5000

### Health Check

```bash
http://localhost:5000/health




