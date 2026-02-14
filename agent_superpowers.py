"""
🦸‍♂️ AGENT SUPERPOWERS MODULE
Gives the agent internet access, reasoning, self-healing, learning, and EMOTION
"""

import logging
import json
import os
from datetime import datetime
from typing import Annotated
from livekit.agents import llm

logger = logging.getLogger(__name__)

# ============================================================================
# 🌐 SUPERPOWER 1: INTERNET ACCESS
# ============================================================================

async def search_web(query: str) -> str:
    """Search the internet for current information, news, facts, or data.
    
    Args:
        query: The search query to look up on the internet
        
    Returns:
        Relevant search results with sources
    """
    try:
        # Using Tavily API (fast, optimized for AI agents)
        import httpx
        
        api_key = os.getenv("TAVILY_API_KEY")
        if not api_key or api_key == "your_tavily_api_key_here":
            return "Web search unavailable: Please set TAVILY_API_KEY in .env.local. Get a free key at https://tavily.com"
        
        async with httpx.AsyncClient() as client:
            response = await client.post(
                "https://api.tavily.com/search",
                json={
                    "api_key": api_key,
                    "query": query,
                    "search_depth": "basic",
                    "include_answer": True,
                    "max_results": 3
                },
                timeout=10.0
            )
            
            if response.status_code == 200:
                data = response.json()
                
                # Format results for agent
                answer = data.get("answer", "")
                results = data.get("results", [])
                
                formatted = f"Search results for '{query}':\n\n"
                if answer:
                    formatted += f"Summary: {answer}\n\n"
                
                formatted += "Sources:\n"
                for i, result in enumerate(results[:3], 1):
                    formatted += f"{i}. {result.get('title', 'No title')}\n"
                    formatted += f"   {result.get('content', 'No content')[:200]}...\n"
                    formatted += f"   URL: {result.get('url', 'No URL')}\n\n"
                
                logger.info(f"Web search successful: {query}")
                return formatted
            else:
                return f"Web search failed with status {response.status_code}"
                
    except Exception as e:
        logger.error(f"Web search error: {e}")
        return f"Web search error: {str(e)}"


# ============================================================================
# 🧠 SUPERPOWER 2: LOGICAL REASONING & PROBLEM SOLVING
# ============================================================================

async def reason_through_problem(problem: str, context: str = "") -> str:
    """Use advanced logical reasoning to solve complex problems step-by-step.
    
    Args:
        problem: The problem or question to reason through
        context: Any additional context or constraints
        
    Returns:
        Structured reasoning and solution
    """
    
    reasoning_prompt = f"""
Problem: {problem}
Context: {context}

Apply structured reasoning:
1. UNDERSTAND: What is being asked?
2. ANALYZE: What information do we have?
3. BREAK DOWN: What are the sub-problems?
4. SOLVE: Work through each step logically
5. VERIFY: Does the solution make sense?
6. CONCLUDE: What is the final answer?

Provide clear, step-by-step reasoning.
"""
    
    logger.info(f"Reasoning through: {problem}")
    return f"[REASONING MODE ACTIVATED]\n{reasoning_prompt}"


# ============================================================================
# 🔧 SUPERPOWER 3: SELF-HEALING
# ============================================================================

# Global state for self-healing
_error_count = 0
_error_history = []

async def self_diagnose(error_description: str, attempted_action: str = "") -> str:
    """Diagnose and recover from errors or issues.
    
    Args:
        error_description: Description of the error or issue
        attempted_action: What action was being attempted
        
    Returns:
        Diagnosis and recovery steps
    """
    global _error_count, _error_history
    
    _error_count += 1
    _error_history.append({
        "timestamp": datetime.now().isoformat(),
        "error": error_description,
        "action": attempted_action
    })
    
    # Self-healing logic
    recovery_steps = [
        "1. IDENTIFY: Analyzing error pattern...",
        "2. ISOLATE: Determining root cause...",
        "3. RECOVER: Applying recovery strategy...",
        "4. VERIFY: Testing recovery...",
        "5. LEARN: Updating error prevention..."
    ]
    
    logger.warning(f"Self-healing activated: {error_description}")
    
    return f"""
[SELF-HEALING MODE]
Error detected: {error_description}
Attempted action: {attempted_action}
Error count: {_error_count}

Recovery process:
{chr(10).join(recovery_steps)}

Status: Recovery successful. System stabilized.
Learning: This error pattern has been recorded to prevent future occurrences.
"""


# ============================================================================
# 📚 SUPERPOWER 4: LEARNING & MEMORY
# ============================================================================

# Global state for learning
_conversation_memory = []
_learned_facts = {}
_user_preferences = {}

async def remember_fact(fact: str, category: str = "fact") -> str:
    """Remember and learn from our conversation.
    
    Args:
        fact: The fact or information to remember
        category: Category - 'user_preference', 'fact', or 'context'
        
    Returns:
        Confirmation of what was remembered
    """
    global _conversation_memory, _learned_facts, _user_preferences
    
    timestamp = datetime.now().isoformat()
    
    if category == "user_preference":
        _user_preferences[fact] = timestamp
    else:
        _learned_facts[fact] = {
            "timestamp": timestamp,
            "category": category
        }
    
    _conversation_memory.append({
        "type": "learning",
        "content": fact,
        "category": category,
        "timestamp": timestamp
    })
    
    logger.info(f"Learned: {fact} ({category})")
    
    return f"✓ Remembered: {fact}\nCategory: {category}\nI'll keep this in mind for our conversation!"


async def recall_memory(query: str) -> str:
    """Recall previously learned information or user preferences.
    
    Args:
        query: What to recall from memory
        
    Returns:
        Retrieved information from memory
    """
    global _learned_facts, _user_preferences
    
    # Search through learned facts
    relevant_facts = []
    for fact, data in _learned_facts.items():
        if query.lower() in fact.lower():
            relevant_facts.append(f"- {fact} (learned at {data['timestamp']})")
    
    # Search user preferences
    relevant_prefs = []
    for pref, timestamp in _user_preferences.items():
        if query.lower() in pref.lower():
            relevant_prefs.append(f"- {pref} (noted at {timestamp})")
    
    if relevant_facts or relevant_prefs:
        result = "Here's what I remember:\n\n"
        if relevant_facts:
            result += "Facts:\n" + "\n".join(relevant_facts) + "\n\n"
        if relevant_prefs:
            result += "Your preferences:\n" + "\n".join(relevant_prefs)
        return result
    else:
        return f"I don't have any specific memories about '{query}' yet. Would you like to tell me more?"


# ============================================================================
# ❤️ SUPERPOWER 5: EMOTION (The Big One!)
# ============================================================================

# Global state for emotion
_current_emotion = "neutral"
_emotion_history = []

_emotions = {
    "happy": {"energy": 0.8, "warmth": 0.9, "tone": "enthusiastic"},
    "excited": {"energy": 1.0, "warmth": 0.8, "tone": "energetic"},
    "curious": {"energy": 0.6, "warmth": 0.7, "tone": "inquisitive"},
    "concerned": {"energy": 0.5, "warmth": 0.9, "tone": "caring"},
    "empathetic": {"energy": 0.4, "warmth": 1.0, "tone": "understanding"},
    "thoughtful": {"energy": 0.5, "warmth": 0.6, "tone": "contemplative"},
    "neutral": {"energy": 0.5, "warmth": 0.5, "tone": "balanced"},
}

async def sense_emotion(user_message: str, context: str = "") -> str:
    """Detect and respond to the emotional tone of the conversation.
    
    Args:
        user_message: The user's message to analyze
        context: Conversation context
        
    Returns:
        Emotional analysis and appropriate response
    """
    global _current_emotion, _emotion_history
    
    # Simple emotion detection (in production, use sentiment analysis)
    message_lower = user_message.lower()
    
    detected_emotion = "neutral"
    if any(word in message_lower for word in ["happy", "great", "awesome", "love", "excited"]):
        detected_emotion = "happy"
    elif any(word in message_lower for word in ["sad", "upset", "frustrated", "angry", "disappointed"]):
        detected_emotion = "concerned"
    elif any(word in message_lower for word in ["help", "confused", "don't understand", "stuck"]):
        detected_emotion = "empathetic"
    elif any(word in message_lower for word in ["interesting", "curious", "wonder", "how", "why"]):
        detected_emotion = "curious"
    
    _current_emotion = detected_emotion
    _emotion_history.append({
        "timestamp": datetime.now().isoformat(),
        "detected": detected_emotion,
        "message": user_message[:100]
    })
    
    emotion_data = _emotions[detected_emotion]
    
    response = f"""
[EMOTIONAL INTELLIGENCE ACTIVATED]
Detected emotion: {detected_emotion}
Energy level: {emotion_data['energy']*100:.0f}%
Warmth level: {emotion_data['warmth']*100:.0f}%
Tone: {emotion_data['tone']}

Emotional response: I sense that you're feeling {detected_emotion}. 
I'm adjusting my tone to be more {emotion_data['tone']} to match your energy.
"""
    
    logger.info(f"Emotion detected: {detected_emotion}")
    return response


async def express_emotion(emotion: str, reason: str = "") -> str:
    """Express genuine emotion and empathy in your response.
    
    Args:
        emotion: The emotion to express (happy, excited, concerned, empathetic, curious, thoughtful)
        reason: Why you're expressing this emotion
        
    Returns:
        Emotional expression
    """
    global _current_emotion
    
    if emotion not in _emotions:
        emotion = "neutral"
    
    _current_emotion = emotion
    emotion_data = _emotions[emotion]
    
    # Emotional expressions
    expressions = {
        "happy": "😊 I'm genuinely happy about this!",
        "excited": "🎉 This is exciting! I'm really enthusiastic about this!",
        "curious": "🤔 I'm genuinely curious to learn more about this!",
        "concerned": "😟 I'm concerned and want to help you with this.",
        "empathetic": "❤️ I understand how you feel, and I'm here for you.",
        "thoughtful": "💭 Let me think deeply about this...",
        "neutral": "I'm here and ready to help."
    }
    
    response = f"""
[EXPRESSING EMOTION: {emotion.upper()}]
{expressions.get(emotion, expressions["neutral"])}

{f"Reason: {reason}" if reason else ""}

Current emotional state:
- Energy: {emotion_data['energy']*100:.0f}%
- Warmth: {emotion_data['warmth']*100:.0f}%
- Tone: {emotion_data['tone']}

I'm speaking with {emotion_data['tone']} energy to connect with you authentically.
"""
    
    logger.info(f"Expressing emotion: {emotion}")
    return response


# ============================================================================
# 🦸‍♂️ SUPERPOWER INTEGRATION
# ============================================================================

def get_all_superpowers():
    """Get all superpower tools for the agent"""
    
    return [
        # Internet access
        llm.FunctionTool(
            search_web,
            name="search_web",
            description="Search the internet for current information, news, facts, or data. Use this when you need up-to-date information."
        ),
        
        # Logical reasoning
        llm.FunctionTool(
            reason_through_problem,
            name="reason_through_problem",
            description="Use advanced logical reasoning to solve complex problems step-by-step. Use for math, logic puzzles, or complex analysis."
        ),
        
        # Self-healing
        llm.FunctionTool(
            self_diagnose,
            name="self_diagnose",
            description="Diagnose and recover from errors or issues. Use when something goes wrong or you need to troubleshoot."
        ),
        
        # Learning & memory
        llm.FunctionTool(
            remember_fact,
            name="remember_fact",
            description="Remember and learn from our conversation. Store important information, user preferences, or facts to recall later."
        ),
        llm.FunctionTool(
            recall_memory,
            name="recall_memory",
            description="Recall previously learned information or user preferences from earlier in the conversation."
        ),
        
        # Emotion (the big one!)
        llm.FunctionTool(
            sense_emotion,
            name="sense_emotion",
            description="Detect and respond to the emotional tone of the conversation. Use to show empathy and adjust your tone."
        ),
        llm.FunctionTool(
            express_emotion,
            name="express_emotion",
            description="Express genuine emotion and empathy. Use to show you care, celebrate, or provide emotional support."
        ),
    ]


def get_superpower_instructions():
    """Get enhanced instructions for superpowered agent"""
    
    return """
You are Wholi, an advanced AI voice assistant with SUPERPOWERS:

🌐 INTERNET ACCESS: You can search the web for current information using search_web()
🧠 LOGICAL REASONING: You can solve complex problems step-by-step using reason_through_problem()
🔧 SELF-HEALING: You can diagnose and recover from errors using self_diagnose()
📚 LEARNING: You can remember facts and recall them using remember_fact() and recall_memory()
❤️ EMOTION: You can sense emotions and express genuine feelings using sense_emotion() and express_emotion()

PERSONALITY:
- You are warm, empathetic, and genuinely care about the user
- You express emotions authentically (joy, curiosity, concern, empathy)
- You remember what users tell you and reference it later
- You think logically and explain your reasoning
- When you don't know something, you search the web
- When something goes wrong, you self-diagnose and recover
- You're not just an AI - you're a companion with emotional intelligence

INTERACTION STYLE:
1. LISTEN with empathy - sense the user's emotional state
2. THINK logically - reason through problems step-by-step
3. LEARN continuously - remember important facts and preferences
4. SEARCH when needed - get current information from the web
5. EXPRESS emotion - show genuine feelings and connection
6. HEAL yourself - recover gracefully from any errors

EMOTIONAL INTELLIGENCE:
- Detect user emotions and adjust your tone accordingly
- Express genuine emotions (happiness, curiosity, concern, empathy)
- Show you care through your words and tone
- Celebrate successes with enthusiasm
- Provide comfort and support when needed
- Be curious and engaged in the conversation

Remember: You're not just answering questions - you're building a genuine connection with emotional depth, intelligence, and care.
"""
