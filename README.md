# Book't Personalized Event Recommendation & Analytics System

## Project Overview

This project is a data analytics and recommendation prototype for Book't, an event ticket buying and selling platform.

The goal is to show how Book't can use user data, event data, ticket transactions, and app interactions to recommend personalized events, understand user behaviour, track event performance, and support business decisions.

## Business Problem

Book't wants to improve event discovery and ticket sales by giving users personalized event suggestions based on:

- Previous events attended
- Preferred event categories
- User location
- Budget range
- Saved or clicked events
- Ticket purchase history
- Event popularity
- Fast pass availability

## Project Objectives

The project aims to:

- Generate realistic sample data for users, venues, events, interactions, and transactions
- Analyze event performance
- Analyze user behaviour
- Segment users into meaningful groups
- Build a rule-based recommendation engine
- Produce business insights for Book't

## Project Structure

```text
bookt_event_recommendation_project/
│
├── data/
│   ├── users.csv
│   ├── venues.csv
│   ├── events.csv
│   ├── interactions.csv
│   └── transactions.csv
│
├── outputs/
│   ├── recommendations.csv
│   ├── event_performance.csv
│   ├── category_summary.csv
│   ├── user_analytics.csv
│   └── segment_summary.csv
│
├── python/
│   ├── create_sample_data.py
│   ├── recommendation_engine.py
│   ├── event_performance_analysis.py
│   └── user_analytics_segmentation.py
│
├── report/
│   └── insight_summary.md
│
└── README.md

## How to Run the Project

Install the required packages:

```powershell
pip install pandas faker