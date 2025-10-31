#!/bin/bash

# Set environment variables for cleaner logs
export TF_CPP_MIN_LOG_LEVEL=2
export CUDA_VISIBLE_DEVICES=-1

# Use PORT from Render or default to 8501
PORT=${PORT:-8501}

echo "Starting Streamlit on port $PORT..."

# Run Streamlit with proper configuration
streamlit run app.py \
  --server.port=$PORT \
  --server.address=0.0.0.0 \
  --server.headless=true \
  --server.enableCORS=false \
  --server.enableXsrfProtection=false \
  --logger.level=info
