# AI-Powered Smart Traffic Optimization System

An AI-driven real-time smart traffic management and adaptive signal optimization platform built using **YOLOv8, OpenCV, FastAPI, and React**.

The system performs intelligent vehicle detection, traffic density analysis, lane-wise congestion monitoring, adaptive traffic signal optimization, and realtime analytics visualization for smart-city traffic management.

---

# Features

## Real-Time Vehicle Detection
- Detects vehicles from traffic video streams using YOLOv8.
- Supports:
  - Cars
  - Motorcycles
  - Buses
  - Trucks

## Vehicle Classification & Tracking
- Classifies detected vehicles.
- Uses object tracking for stable realtime analytics.
- Assigns unique tracking IDs.

## Traffic Density Analysis
- Analyzes traffic congestion levels dynamically.
- Congestion levels:
  - Low
  - Medium
  - High
  - Critical

## Adaptive Signal Optimization
- Dynamically adjusts green signal timing based on:
  - Vehicle density
  - Lane congestion
  - Emergency vehicles

## Lane-Wise Traffic Analysis
- Separately analyzes:
  - Left lane
  - Center lane
  - Right lane

## Emergency Vehicle Prioritization
- Detects emergency vehicles.
- Gives signal priority for:
  - Ambulances
  - Fire trucks
  - Police vehicles

## Realtime Traffic Analytics Dashboard
- Interactive React dashboard.
- Displays:
  - Vehicle count
  - Traffic density
  - Signal timing
  - Lane statistics
  - Traffic analytics charts

## Realtime Traffic Trend Visualization
- Live updating analytics graphs.
- Tracks traffic fluctuations over time.

## AI Detection Visualization
- Bounding boxes
- Vehicle labels
- Confidence scores
- Tracking IDs

---

# Tech Stack

## Backend
- Python
- FastAPI
- OpenCV
- YOLOv8
- NumPy

## Frontend
- React
- Recharts
- JavaScript

## AI / Computer Vision
- YOLOv8 Object Detection
- Multi-Object Tracking
- Traffic Density Analytics

---

# Project Architecture

```text
Traffic Video / Camera Feed
            ↓
OpenCV Frame Processing
            ↓
YOLOv8 Vehicle Detection
            ↓
Vehicle Classification & Tracking
            ↓
Traffic Analytics Engine
            ↓
Lane Analysis & Density Estimation
            ↓
Adaptive Signal Optimization
            ↓
FastAPI Backend APIs
            ↓
React Realtime Dashboard