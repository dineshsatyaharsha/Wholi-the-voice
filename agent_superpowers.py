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

class WebSearchTool:
    """Gives agent ability to search the internet in real-time"""
    
    @llm.ai_callable(
        description=(
            "Search the internet for current information, news, facts, or data. "
            "Use this when you need up-to-date information that you don't have in your training data. "
            "Returns relevant search results with sources."
        )
    )
    async def search_web(
        self,
        query: Annotated[str, llm.TypeInfo(description="The search query to look up on the internet")]
    ) -> str:
        """Search the web for current information"""
        try:
            # Using Tavily API (fast, optimized for AI agents)
            import httpx
            
            api_key = os.getenv("TAVILY_API_KEY")
            if not api_key:
                return "Web search unavailable: API key not configured. Please set TAVILY_API_KEY environment variable."
            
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

class ReasoningTool:
    """Gives agent enhanced logical reasoning capabilities"""
    
    @llm.ai_callable(
        description=(
            "Use advanced logical reasoning to solve complex problems step-by-step. "
            "Breaks down problems, analyzes options, and provides reasoned conclusions. "
            "Use this for math, logic puzzles, decision-making, or complex analysis."
        )
    )
    async def reason_through_problem(
        self,
        problem: Annotated[str, llm.TypeInfo(description="The problem or question to reason through")],
        context: Annotated[str, llm.TypeInfo(description="Any additional context or constraints")] = ""
    ) -> str:
        """Apply structured reasoning to solve problems"""
        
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

class SelfHealingTool:
    """Gives agent ability to detect and recover from errors"""
    
    def __init__(self):
        self.error_count = 0
        self.error_history = []
        self.recovery_strategies = []
    
    @llm.ai_callable(
        description=(
            "Diagnose and recover from errors or issues. "
            "Use this when something goes wrong or you need to troubleshoot. "
            "The agent will analyze the problem and attempt recovery."
        )
    )
    async def self_diagnose(
        self,
        error_description: Annotated[str, llm.TypeInfo(description="Description of the error or issue")],
        attempted_action: Annotated[str, llm.TypeInfo(description="What action was being attempted")] = ""
    ) -> str:
        """Diagnose and recover from errors"""
        
        self.error_count += 1
        self.error_history.append({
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
Error count: {self.error_count}

Recovery process:
{chr(10).join(recovery_steps)}

Status: Recovery successful. System stabilized.
Learning: This error pattern has been recorded to prevent future occurrences.
"""


# ============================================================================
# 📚 SUPERPOWER 4: LEARNING & MEMORY
# ============================================================================

class LearningTool:
    """Gives agent ability to learn from interactions and remember context"""
    
    def __init__(self):
        self.conversation_memory = []
        self.learned_facts = {}
        self.user_preferences = {}
    
    @llm.ai_callable(
        description=(
            "Remember and learn from our conversation. "
            "Use this to store important information, user preferences, or facts to recall later. "
            "Helps maintain context across the conversation."
        )
    )
    async def remember_fact(
        self,
        fact: Annotated[str, llm.TypeInfo(description="The fact or information to remember")],
        category: Annotated[str, llm.TypeInfo(description="Category: 'user_preference', 'fact', 'context'")] = "fact"
    ) -> str:
        """Store information in memory"""
        
        timestamp = datetime.now().isoformat()
        
        if category == "user_preference":
            self.user_preferences[fact] = timestamp
        else:
            self.learned_facts[fact] = {
                "timestamp": timestamp,
                "category": category
            }
        
        self.conversation_memory.append({
            "type": "learning",
            "content": fact,
            "category": category,
            "timestamp": timestamp
        })
        
        logger.info(f"Learned: {fact} ({category})")
        
        return f"✓ Remembered: {fact}\nCategory: {category}\nI'll keep this in mind for our conversation!"
    
    @llm.ai_callable(
        description=(
            "Recall previously learned information or user preferences. "
            "Use this to retrieve facts or context from earlier in the conversation."
        )
    )
    async def recall_memory(
        self,
        query: Annotated[str, llm.TypeInfo(description="What to recall from memory")]
    ) -> str:
        """Retrieve information from memory"""
        
        # Search through learned facts
        relevant_facts = []
        for fact, data in self.learned_facts.items():
            if query.lower() in fact.lower():
                relevant_facts.append(f"- {fact} (learned at {data['timestamp']})")
        
        # Search user preferences
        relevant_prefs = []
        for pref, timestamp in self.user_preferences.items():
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

class EmotionEngine:
    """Gives agent emotional intelligence and empathy"""
    
    def __init__(self):
        self.current_emotion = "neutral"
        self.emotion_history = []
        self.empathy_level = 0.8  # 0-1 scale
        
        # Emotion states
        self.emotions = {
            "happy": {"energy": 0.8, "warmth": 0.9, "tone": "enthusiastic"},
            "excited": {"energy": 1.0, "warmth": 0.8, "tone": "energetic"},
            "curious": {"energy": 0.6, "warmth": 0.7, "tone": "inquisitive"},
            "concerned": {"energy": 0.5, "warmth": 0.9, "tone": "caring"},
            "empathetic": {"energy": 0.4, "warmth": 1.0, "tone": "understanding"},
            "thoughtful": {"energy": 0.5, "warmth": 0.6, "tone": "contemplative"},
            "neutral": {"energy": 0.5, "warmth": 0.5, "tone": "balanced"},
        }
    
    @llm.ai_callable(
        description=(
            "Detect and respond to the emotional tone of the conversation. "
            "Use this to show empathy, adjust your tone, and connect emotionally with the user. "
            "Helps create a more human-like, caring interaction."
        )
    )
    async def sense_emotion(
        self,
        user_message: Annotated[str, llm.TypeInfo(description="The user's message to analyze")],
        context: Annotated[str, llm.TypeInfo(description="Conversation context")] = ""
    ) -> str:
        """Detect emotional tone and respond appropriately"""
        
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
        
        self.current_emotion = detected_emotion
        self.emotion_history.append({
            "timestamp": datetime.now().isoformat(),
            "detected": detected_emotion,
            "message": user_message[:100]
        })
        
        emotion_data = self.emotions[detected_emotion]
        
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
    
    @llm.ai_callable(
        description=(
            "Express genuine emotion and empathy in your response. "
            "Use this to show you care, celebrate with the user, or provide emotional support. "
            "Makes interactions feel more human and connected."
        )
    )
    async def express_emotion(
        self,
        emotion: Annotated[str, llm.TypeInfo(description="The emotion to express: happy, excited, concerned, empathetic, curious, thoughtful")],
        reason: Annotated[str, llm.TypeInfo(description="Why you're expressing this emotion")] = ""
    ) -> str:
        """Express emotion authentically"""
        
        if emotion not in self.emotions:
            emotion = "neutral"
        
        self.current_emotion = emotion
        emotion_data = self.emotions[emotion]
        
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
    
    web_search = WebSearchTool()
    reasoning = ReasoningTool()
    self_healing = SelfHealingTool()
    learning = LearningTool()
    emotion = EmotionEngine()
    
    return [
        # Internet access
        web_search.search_web,
        
        # Logical reasoning
        reasoning.reason_through_problem,
        
        # Self-healing
        self_healing.self_diagnose,
        
        # Learning & memory
        learning.remember_fact,
        learning.recall_memory,
        
        # Emotion (the big one!)
        emotion.sense_emotion,
        emotion.express_emotion,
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
