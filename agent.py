import logging
import os
from livekit.agents import AutoSubscribe, JobContext, WorkerOptions, cli
from livekit.agents.voice import Agent, AgentSession
from livekit.plugins import openai, silero

# Import superpowers
from agent_superpowers import get_all_superpowers, get_superpower_instructions

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load configuration from environment
LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4o-mini")
AGENT_NAME = os.getenv("AGENT_NAME", "Wholi")


async def entrypoint(ctx: JobContext):
    try:
        logger.info(f"🦸‍♂️ SUPERPOWERED Agent starting for room: {ctx.room.name}")
        
        # Connect to the room
        await ctx.connect(auto_subscribe=AutoSubscribe.AUDIO_ONLY)
        logger.info("✓ Connected to room successfully")
        
        # Get all superpowers
        superpowers = get_all_superpowers()
        logger.info(f"✓ Loaded {len(superpowers)} superpowers: Internet, Reasoning, Self-Healing, Learning, Emotion")
        
        # Create the SUPERPOWERED agent
        agent = Agent(
            instructions=get_superpower_instructions(),
            vad=silero.VAD.load(),
            stt=openai.STT(),
            llm=openai.LLM(model=LLM_MODEL),
            tts=openai.TTS(voice="alloy"),  # Warm, friendly voice
            tools=superpowers,  # 🦸‍♂️ SUPERPOWERS ACTIVATED!
        )
        logger.info(f"✓ Superpowered agent created with model: {LLM_MODEL}")
        logger.info("✓ Superpowers: 🌐 Internet | 🧠 Reasoning | 🔧 Self-Healing | 📚 Learning | ❤️ Emotion")
        
        # Create the agent session
        session = AgentSession()
        
        # Start the session with the agent and room
        logger.info("🚀 Starting superpowered agent session...")
        await session.start(agent, room=ctx.room)
        logger.info("✅ Superpowered agent session started successfully!")
        
    except Exception as e:
        logger.error(f"❌ Agent failed with error: {e}", exc_info=True)
        raise


if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))
