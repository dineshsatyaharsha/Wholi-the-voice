import logging
import os
from livekit.agents import AutoSubscribe, JobContext, WorkerOptions, cli
from livekit.agents.voice import Agent, AgentSession
from livekit.plugins import openai, silero

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load configuration from environment
LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4o-mini")
AGENT_NAME = os.getenv("AGENT_NAME", "Wholi")


async def entrypoint(ctx: JobContext):
    try:
        logger.info(f"Agent starting for room: {ctx.room.name}")
        
        # Connect to the room
        await ctx.connect(auto_subscribe=AutoSubscribe.AUDIO_ONLY)
        logger.info("Connected to room successfully")
        
        # Create the agent with instructions
        agent = Agent(
            instructions=(
                f"You are a helpful and friendly voice assistant named {AGENT_NAME}. "
                "When a user first joins, greet them warmly and introduce yourself. "
                "Ask how you can help them today. "
                "Keep your responses concise, natural, and conversational. "
                "Be proactive and engaging."
            ),
            vad=silero.VAD.load(),
            stt=openai.STT(),
            llm=openai.LLM(model=LLM_MODEL),
            tts=openai.TTS(),
        )
        logger.info(f"Agent created with model: {LLM_MODEL}")
        
        # Create the agent session
        session = AgentSession()
        
        # Start the session with the agent and room
        logger.info("Starting agent session...")
        await session.start(agent, room=ctx.room)
        logger.info("Agent session started successfully")
        
    except Exception as e:
        logger.error(f"Agent failed with error: {e}", exc_info=True)
        raise


if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))
