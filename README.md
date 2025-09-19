# The Price is Right - Autonomous Multi-Agent System

An autonomous AI agent framework that hunts for online deals and sends push notifications when it finds significant discounts.

## Overview

This project combines multiple AI techniques including fine-tuned LLMs, RAG (Retrieval-Augmented Generation), ensemble modeling, and agentic workflows to create a sophisticated deal discovery system.

## Key Technologies

- **LLMs**: Qwen/Qwen2.5-7B-Instruct-1M, GPT-4o-mini, DeepSeek
- **ML**: Scikit-learn, Random Forest, Linear Regression, t-SNE
- **Vector DB**: ChromaDB for semantic search
- **Cloud**: Modal for serverless AI model deployment
- **UI**: Gradio for web interface
- **Agents**: Multi-agent architecture with specialized roles

## Architecture

The system consists of several interconnected agents:

- **Scanner Agent**: Monitors RSS feeds for new deals
- **Specialist Agent**: Uses fine-tuned Llama model for price estimation
- **Frontier Agent**: Uses RAG with GPT-4o-mini for contextual pricing
- **Random Forest Agent**: Traditional ML approach with transformer embeddings
- **Ensemble Agent**: Combines all three pricing approaches optimally
- **Planning Agent**: Orchestrates the entire workflow
- **Messaging Agent**: Handles user notifications

## Setup

1. Install dependencies from `requirements.txt`
2. Set up environment variables (see `.env.example`)
3. Deploy Modal services
4. Run `python price_is_right_final.py`

## Environment Variables

Create a `.env` file with your API keys:
