# Wholi Voice Agent - Infrastructure & Decision Flow

## System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────┐
│                           USER'S BROWSER                                 │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │  Next.js Frontend (localhost:3000)                                │  │
│  │  ┌─────────────┐  ┌──────────────┐  ┌─────────────────────────┐  │  │
│  │  │ Welcome View│  │ Session View │  │ Audio Visualizer        │  │  │
│  │  │ - Start Call│  │ - Chat UI    │  │ - Bar/Grid/Wave/Aura    │  │  │
│  │  │ - Config    │  │ - Controls   │  │ - Real-time feedback    │  │  │
│  │  └─────────────┘  └──────────────┘  └─────────────────────────┘  │  │
│  │                                                                     │  │
│  │  ┌──────────────────────────────────────────────────────────────┐ │  │
│  │  │ LiveKit Client SDK                                           │ │  │
│  │  │ - WebRTC Connection                                          │ │  │
│  │  │ - Audio/Video Tracks                                         │ │  │
│  │  │ - Room Management                                            │ │  │
│  │  └──────────────────────────────────────────────────────────────┘ │  │
│  └───────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    │ WebSocket (WSS)
                                    │ Audio/Video Streams
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                    LIVEKIT CLOUD SERVER                                  │
│                  (wss://yoli-3pkbjo5w.livekit.cloud)                    │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │  Room Management                                                   │  │
│  │  - Creates unique rooms per session                                │  │
│  │  - Manages participants                                            │  │
│  │  - Routes audio/video streams                                      │  │
│  │  - Handles WebRTC signaling                                        │  │
│  └───────────────────────────────────────────────────────────────────┘  │
│                                                                           │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │  Agent Dispatch System                                             │  │
│  │  - Detects when user joins room                                    │  │
│  │  - Dispatches job to available agent worker                        │  │
│  │  - Monitors agent health                                           │  │
│  └───────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    │ Agent Protocol
                                    │ Job Requests
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                    PYTHON AGENT WORKER (Local)                           │
│                         (agent.py - dev mode)                            │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │  LiveKit Agents Framework                                          │  │
│  │  - Receives job requests from LiveKit                              │  │
│  │  - Connects to room as participant                                 │  │
│  │  - Manages agent lifecycle                                         │  │
│  └───────────────────────────────────────────────────────────────────┘  │
│                                                                           │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │  AgentSession                                                      │  │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐               │  │
│  │  │    VAD      │  │     STT     │  │     LLM     │               │  │
│  │  │  (Silero)   │  │  (OpenAI)   │  │(GPT-4o-mini)│               │  │
│  │  │             │  │             │  │             │               │  │
│  │  │ Detects     │  │ Converts    │  │ Generates   │               │  │
│  │  │ speech      │  │ speech to   │  │ responses   │               │  │
│  │  │ activity    │  │ text        │  │             │               │  │
│  │  └─────────────┘  └─────────────┘  └─────────────┘               │  │
│  │                                                                     │  │
│  │  ┌─────────────┐                                                   │  │
│  │  │     TTS     │                                                   │  │
│  │  │  (OpenAI)   │                                                   │  │
│  │  │             │                                                   │  │
│  │  │ Converts    │                                                   │  │
│  │  │ text to     │                                                   │  │
│  │  │ speech      │                                                   │  │
│  │  └─────────────┘                                                   │  │
│  └───────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    │ API Calls
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                         OPENAI API                                       │
│  - Speech-to-Text (Whisper)                                             │
│  - Language Model (GPT-4o-mini)                                         │
│  - Text-to-Speech (TTS)                                                 │
└─────────────────────────────────────────────────────────────────────────┘
```

## Decision Flow Diagram

```
START: User opens browser
    │
    ▼
┌─────────────────────────────────────┐
│ Frontend loads at localhost:3000    │
│ - Displays Welcome View             │
│ - Shows "Start call" button         │
└─────────────────────────────────────┘
    │
    ▼
User clicks "Start call"
    │
    ▼
┌─────────────────────────────────────┐
│ Browser requests microphone access  │
└─────────────────────────────────────┘
    │
    ├─── Permission Denied ──► Show error, retry
    │
    └─── Permission Granted
         │
         ▼
┌─────────────────────────────────────┐
│ Frontend calls API endpoint         │
│ GET /api/connection-details         │
│ - Generates LiveKit token           │
│ - Returns room name & credentials   │
└─────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────┐
│ LiveKit Client SDK connects         │
│ - Establishes WebSocket connection  │
│ - Joins room on LiveKit server      │
│ - Publishes audio track             │
└─────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────┐
│ LiveKit Server detects user joined  │
│ - Triggers agent dispatch           │
│ - Sends job request to agent worker │
└─────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────┐
│ Python Agent Worker receives job    │
│ - Connects to same room             │
│ - Initializes AgentSession          │
│ - Starts listening                  │
└─────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────┐
│ AgentSession.start() begins         │
│ - VAD monitors audio stream         │
│ - Waits for user speech             │
└─────────────────────────────────────┘
    │
    ▼
User speaks
    │
    ▼
┌─────────────────────────────────────┐
│ VAD (Silero) detects speech         │
│ - Identifies speech start/end       │
│ - Buffers audio segment             │
└─────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────┐
│ STT (OpenAI Whisper) processes      │
│ - Converts audio to text            │
│ - Returns transcription             │
└─────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────┐
│ LLM (GPT-4o-mini) generates reply   │
│ - Receives user message             │
│ - Processes with context            │
│ - Generates response text           │
└─────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────┐
│ TTS (OpenAI) synthesizes speech     │
│ - Converts text to audio            │
│ - Streams audio back                │
└─────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────┐
│ Agent publishes audio to room       │
│ - Sends audio track via LiveKit     │
└─────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────┐
│ User hears agent response           │
│ - Audio plays in browser            │
│ - Visualizer shows activity         │
│ - Transcript updates                │
└─────────────────────────────────────┘
    │
    ▼
    ├─── User speaks again ──► Loop back to "User speaks"
    │
    └─── User clicks "Leave" ──► Disconnect & cleanup
```

## Component Interaction Flow

```
┌──────────────┐         ┌──────────────┐         ┌──────────────┐
│   Browser    │         │   LiveKit    │         │    Agent     │
│   Frontend   │         │    Server    │         │    Worker    │
└──────┬───────┘         └──────┬───────┘         └──────┬───────┘
       │                        │                        │
       │ 1. Start Call          │                        │
       ├───────────────────────►│                        │
       │                        │                        │
       │ 2. Join Room           │                        │
       │    (WebRTC)            │                        │
       ├───────────────────────►│                        │
       │                        │                        │
       │                        │ 3. Dispatch Agent      │
       │                        ├───────────────────────►│
       │                        │                        │
       │                        │ 4. Agent Joins Room    │
       │                        │◄───────────────────────┤
       │                        │                        │
       │ 5. Audio Stream        │                        │
       ├───────────────────────►│                        │
       │                        │                        │
       │                        │ 6. Forward Audio       │
       │                        ├───────────────────────►│
       │                        │                        │
       │                        │                        │ 7. Process
       │                        │                        │    (VAD→STT→LLM→TTS)
       │                        │                        │
       │                        │ 8. Agent Audio         │
       │                        │◄───────────────────────┤
       │                        │                        │
       │ 9. Receive Audio       │                        │
       │◄───────────────────────┤                        │
       │                        │                        │
       │ 10. Play & Visualize   │                        │
       │                        │                        │
```

## Data Flow

```
User Speech (Audio)
    │
    ▼
[Microphone] → [Browser] → [WebRTC] → [LiveKit Server]
                                            │
                                            ▼
                                    [Agent Worker]
                                            │
                                            ▼
                                    [VAD Detection]
                                            │
                                            ▼
                                    [Audio Buffer]
                                            │
                                            ▼
                            ┌───────────────┴───────────────┐
                            ▼                               ▼
                    [OpenAI Whisper API]          [Silero VAD Model]
                            │                               │
                            ▼                               │
                    [Text Transcription]                    │
                            │                               │
                            ▼                               │
                    [GPT-4o-mini API]                       │
                            │                               │
                            ▼                               │
                    [Response Text]                         │
                            │                               │
                            ▼                               │
                    [OpenAI TTS API]                        │
                            │                               │
                            ▼                               │
                    [Audio Response]                        │
                            │                               │
                            └───────────────┬───────────────┘
                                            │
                                            ▼
                                    [LiveKit Server]
                                            │
                                            ▼
                                    [Browser WebRTC]
                                            │
                                            ▼
                                    [Audio Output + Visualizer]
```

## Key Technologies

### Frontend Stack
- **Next.js 15** - React framework with server-side rendering
- **React 19** - UI library
- **LiveKit Client SDK** - WebRTC client for real-time communication
- **Tailwind CSS** - Styling
- **shadcn/ui** - UI component library
- **Agents UI Components** - Pre-built voice agent UI components

### Backend Stack
- **Python 3.13** - Runtime
- **LiveKit Agents Framework** - Agent orchestration
- **Silero VAD** - Voice Activity Detection (local model)
- **OpenAI Whisper** - Speech-to-Text (API)
- **OpenAI GPT-4o-mini** - Language Model (API)
- **OpenAI TTS** - Text-to-Speech (API)

### Infrastructure
- **LiveKit Cloud** - Real-time communication server
- **WebRTC** - Peer-to-peer audio/video protocol
- **WebSocket** - Persistent connection for signaling

## Environment Variables

```
# LiveKit Configuration
LIVEKIT_URL=wss://yoli-3pkbjo5w.livekit.cloud
LIVEKIT_API_KEY=API4UqsqTZykmd5
LIVEKIT_API_SECRET=467Etp92lRYfbteOMSckFXEKPAj2xoF0yr1mqw5Guku

# OpenAI Configuration
OPENAI_API_KEY=sk-proj-...

# Agent Configuration
AGENT_NAME=  # Empty for automatic dispatch
```

## Deployment Architecture

```
Production Setup:

┌─────────────────┐
│   Vercel/AWS    │  ← Next.js Frontend
│   (Frontend)    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  LiveKit Cloud  │  ← WebRTC Server
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   AWS/GCP/DO    │  ← Python Agent Worker
│  (Agent Server) │     (Docker container)
└─────────────────┘
```

## Security Flow

1. **Frontend Authentication**
   - User connects → Frontend generates JWT token
   - Token includes room name, permissions, expiry
   - Signed with LIVEKIT_API_SECRET

2. **Agent Authentication**
   - Agent uses API key/secret to register with LiveKit
   - Receives job assignments for specific rooms
   - Validates room access before joining

3. **API Security**
   - OpenAI API key stored server-side only
   - Never exposed to browser
   - Rate limiting on API calls

## Performance Considerations

- **Latency**: ~200-500ms end-to-end (speech → response)
- **VAD**: Local processing, <10ms detection
- **STT**: OpenAI Whisper, ~100-200ms
- **LLM**: GPT-4o-mini, ~500-1000ms
- **TTS**: OpenAI TTS, ~200-400ms
- **Network**: WebRTC optimized for low latency

## Scalability

- **Horizontal Scaling**: Multiple agent workers can run in parallel
- **Load Balancing**: LiveKit automatically distributes jobs
- **Room Isolation**: Each session gets unique room
- **Stateless Agents**: Workers can be added/removed dynamically
