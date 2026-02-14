#!/bin/bash

# Secure Agent Startup Script
# This script loads environment variables from .env.local and starts the agent
# without exposing API keys in the command line or process list

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}🚀 Starting Wholi Voice Agent${NC}"

# Check if .env.local exists
if [ ! -f .env.local ]; then
    echo -e "${RED}❌ Error: .env.local file not found${NC}"
    echo "Please create .env.local with your API keys"
    exit 1
fi

# Check if virtual environment exists
if [ ! -d venv ]; then
    echo -e "${YELLOW}⚠️  Virtual environment not found. Creating...${NC}"
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
else
    source venv/bin/activate
fi

# Verify required environment variables
echo -e "${GREEN}✓ Loading environment variables${NC}"
export $(grep -v '^#' .env.local | xargs)

# Check required variables
if [ -z "$LIVEKIT_URL" ]; then
    echo -e "${RED}❌ Error: LIVEKIT_URL not set in .env.local${NC}"
    exit 1
fi

if [ -z "$LIVEKIT_API_KEY" ]; then
    echo -e "${RED}❌ Error: LIVEKIT_API_KEY not set in .env.local${NC}"
    exit 1
fi

if [ -z "$LIVEKIT_API_SECRET" ]; then
    echo -e "${RED}❌ Error: LIVEKIT_API_SECRET not set in .env.local${NC}"
    exit 1
fi

if [ -z "$OPENAI_API_KEY" ]; then
    echo -e "${RED}❌ Error: OPENAI_API_KEY not set in .env.local${NC}"
    exit 1
fi

echo -e "${GREEN}✓ All required environment variables are set${NC}"
echo -e "${GREEN}✓ Starting agent in development mode${NC}"
echo ""

# Start the agent
python agent.py dev
