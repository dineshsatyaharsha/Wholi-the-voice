# Voice Agent

A voice agent application built with LiveKit Agents, providing a real-time voice interface using Agents UI components and LiveKit JavaScript SDK.

## Screenshot

![Voice Agent App](./screenshot.png)

> Add your screenshot here by replacing `screenshot.png` with your actual screenshot file

## Features

- Real-time voice interaction with LiveKit Agents
- Camera video streaming support
- Screen sharing capabilities
- Multiple audio visualizer styles (`bar`, `grid`, `radial`, `wave`, `aura`)
- Virtual avatar integration
- Light/dark theme switching with system preference detection
- Customizable branding, colors, and UI text via configuration

## Project Structure

```
voice-agent/
├── app/
│   ├── api/
├── components/
│   ├── agents-ui/     - Agents UI components
│   ├── ai-elements/   - AI Elements components
│   ├── app/           - App-specific components
│   ├── ui/            - Primitive shadcn/ui components
├── fonts/
├── hooks/
├── lib/
├── public/
└── package.json
```

## Getting Started

Install dependencies:

```bash
pnpm install
```

Configure your LiveKit credentials in `.env.local` (copy `.env.example`):

```env
LIVEKIT_API_KEY=your_livekit_api_key
LIVEKIT_API_SECRET=your_livekit_api_secret
LIVEKIT_URL=https://your-livekit-server-url

# Agent dispatch
AGENT_NAME=
```

Run the development server:

```bash
pnpm dev
```

Open [http://localhost:3000](http://localhost:3000) in your browser.

## Configuration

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
  // ... more options
};
```

### Audio Visualizer Presets

Set `audioVisualizerType` in `app-config.ts`:
- `bar` - vertical bars
- `grid` - dot grid
- `radial` - circular bars
- `wave` - oscilloscope-style wave
- `aura` - shader-based aura

## Scripts

- `pnpm dev` - Start development server
- `pnpm build` - Build for production
- `pnpm start` - Start production server
- `pnpm lint` - Run ESLint
- `pnpm format` - Format code with Prettier

## Tech Stack

- Next.js 15
- React 19
- LiveKit Client SDK
- Tailwind CSS
- shadcn/ui components

## License

See LICENSE file for details.
