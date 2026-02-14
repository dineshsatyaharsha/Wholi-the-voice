# Wholi - The Voice Agent 🎙️

An intelligent voice assistant powered by LiveKit Agents and OpenAI, built by Dinesh Satya Harsha Koya.

## 🚀 Features

- Real-time voice conversations with AI
- Secure API key management
- Rate limiting and abuse protection
- Microphone permission handling
- Connection state monitoring
- Error handling and recovery
- Comprehensive logging
- Camera video streaming support
- Screen sharing capabilities
- Multiple audio visualizer styles
- Light/dark theme switching

## 🔒 Security Features

- ✅ Environment-based API key management
- ✅ Rate limiting (10 connections/minute per IP)
- ✅ Secure startup script (no exposed keys)
- ✅ Input validation and error handling
- ✅ Connection state monitoring

## 📋 Prerequisites

- Node.js 18+ and pnpm
- Python 3.11+
- LiveKit Cloud account
- OpenAI API key

## 🛠️ Setup

### 1. Clone and Install

```bash
git clone https://github.com/dineshsatyaharsha/Wholi-the-voice.git
cd Wholi-the-voice
pnpm install
```

### 2. Configure Environment Variables

Copy `.env.example` to `.env.local` and fill in your credentials:

```bash
cp .env.example .env.local
```

Edit `.env.local`:
```env
# LiveKit credentials from https://cloud.livekit.io
LIVEKIT_API_KEY=your_api_key
LIVEKIT_API_SECRET=your_api_secret
LIVEKIT_URL=wss://your-project.livekit.cloud

# OpenAI API key
OPENAI_API_KEY=sk-proj-...

# Agent configuration
AGENT_NAME=Wholi
LLM_MODEL=gpt-4o-mini
```

### 3. Install Python Dependencies

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## 🎯 Running the Application

### Option 1: Using Secure Startup Script (Recommended)

```bash
# Terminal 1: Start the frontend
pnpm dev

# Terminal 2: Start the agent securely
./start-agent.sh
```

### Option 2: Manual Start

```bash
# Terminal 1: Start the frontend
pnpm dev

# Terminal 2: Start the agent
source venv/bin/activate
export $(grep -v '^#' .env.local | xargs)
python agent.py dev
```

### Access the Application

Open [http://localhost:3000](http://localhost:3000) in your browser.

## 🔧 Development

### Project Structure

```
├── agent.py                 # Voice agent backend
├── start-agent.sh          # Secure startup script
├── app/                    # Next.js app directory
│   ├── api/               # API routes
│   └── page.tsx           # Main page
├── components/            # React components
│   ├── agents-ui/        # Agent UI components
│   ├── ai-elements/      # AI Elements components
│   └── app/              # App components
├── lib/                  # Utilities
│   ├── rate-limiter.ts  # Rate limiting
│   └── utils.ts         # Helper functions
└── .env.local           # Environment variables (DO NOT COMMIT)
```

### Key Files

- `agent.py` - Voice agent with error handling and logging
- `start-agent.sh` - Secure startup without exposing API keys
- `lib/rate-limiter.ts` - Rate limiting for API protection
- `components/app/welcome-view.tsx` - Microphone permission handling
- `components/app/session-view.tsx` - Connection state monitoring

### Configuration

Customize branding and features in `app-config.ts`:

```ts
export const APP_CONFIG_DEFAULTS: AppConfig = {
  companyName: 'Dinesh Satya Harsha Koya',
  pageTitle: 'Voice Agent',
  pageDescription: 'A voice agent application',
  
  supportsChatInput: true,
  supportsVideoInput: true,
  supportsScreenShare: true,
  
  logo: '/lk-logo.svg',
  accent: '#002cf2',
  startButtonText: 'Start call',
  
  // Audio visualizer options: 'bar', 'grid', 'radial', 'wave', 'aura'
  audioVisualizerType: 'bar',
};
```

## 🧪 Testing

```bash
# Run linting
pnpm lint

# Format code
pnpm format

# Check formatting
pnpm format:check
```

## 📊 Monitoring

The agent includes comprehensive logging:

```bash
# View agent logs in real-time
python agent.py dev  # Logs to console
```

## 🚨 Troubleshooting

### Microphone Not Working
1. Check browser permissions (chrome://settings/content/microphone)
2. Ensure HTTPS or localhost
3. Try a different browser

### Agent Not Connecting
1. Verify `.env.local` has correct credentials
2. Check LiveKit Cloud dashboard for errors
3. Review agent logs for error messages

### Rate Limit Errors
- Wait 1 minute between connection attempts
- Check if multiple tabs are open
- Contact support if issue persists

## 📈 Performance

- Connection time: ~2-3 seconds
- Response latency: ~500ms-1s
- Rate limit: 10 connections/minute per IP
- Max concurrent users: Depends on LiveKit plan

## 🔐 Security Best Practices

1. **Never commit `.env.local`** - It's in `.gitignore`
2. **Use the secure startup script** - Prevents key exposure
3. **Rotate API keys regularly** - Every 90 days minimum
4. **Monitor usage** - Check LiveKit and OpenAI dashboards
5. **Set up billing alerts** - Prevent unexpected charges

## 📝 Scripts

- `pnpm dev` - Start development server
- `pnpm build` - Build for production
- `pnpm start` - Start production server
- `pnpm lint` - Run ESLint
- `pnpm format` - Format code with Prettier
- `./start-agent.sh` - Start agent securely

## 🛠️ Tech Stack

- Next.js 15
- React 19
- LiveKit Client SDK & Agents
- OpenAI GPT-4o-mini
- Tailwind CSS
- shadcn/ui components
- Python 3.13

## 📝 License

MIT License - see LICENSE file

## 👤 Author

**Dinesh Satya Harsha Koya**
- GitHub: [@dineshsatyaharsha](https://github.com/dineshsatyaharsha)
- Project: [Wholi-the-voice](https://github.com/dineshsatyaharsha/Wholi-the-voice)

## 🙏 Acknowledgments

- Built with [LiveKit Agents](https://docs.livekit.io/agents/)
- Powered by [OpenAI](https://openai.com/)
- UI components from [shadcn/ui](https://ui.shadcn.com/)

## 📚 Documentation

- [Architecture](./ARCHITECTURE.md) - System architecture and design
- [Decision Flow](./DECISION_FLOW.md) - Decision flow diagrams
- [Gap Analysis](./GAP_ANALYSIS.md) - Missing features analysis
- [Critical Issues](./CRITICAL_ISSUES_FOUND.md) - Security and bug audit
- [YC Evaluation](./YC_ACCELERATOR_EVALUATION.md) - Accelerator readiness

---

**Status**: ✅ Production-ready with security hardening applied
