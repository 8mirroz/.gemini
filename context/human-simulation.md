# Invisible AI - Human Simulation & Psycholinguistics

## 🧠 Philosophy of Mimicry
The goal is "Invisible AI" — software that doesn't just answer questions but participates in digital life like a human. This requires moving beyond raw GPT processing to behavioral modeling.

---

## ⚙️ Technical Implementation

### 1. The Rhythms of Typing
- **Standard Delay:** `(msg_length / avg_typing_speed) * variation_factor`.
- **Chat Action:** Invoke `sendChatAction('typing')` in intervals of 4.5–5 seconds during "thinking" and "typing" phases.
- **Natural Pauses:** Adding 0.5s–2s between sentences or when "re-reading" context.

### 2. Message Chunking
Humans rarely send a single 500-word paragraph.
- **Logic:** Break responses at logical sentence ends or transition words ("also...", "by the way...").
- **Effect:** Creates a sequence of notifications, mirroring real user behavior.

### 3. Deliberate Imperfections
- **Casing:** Occasional lowercase starts or missing final punctuation in casual chats.
- **Slang & Fillers:** Using "hmm", "well", "ah", "lol" appropriately based on the persona's age and background.
- **Reactions:** Using Telegram emoji reactions to acknowledge messages instead of always replying with text.

---

## 🗣️ Psycholinguistic Patterns
- **Mirroring:** Gradually adopting the user's level of formality and vocabulary.
- **Pacing:** Matching the user's response speed (fast for urgent topics, relaxed for casual talk).
- **Validation:** Starting replies with empathetic markers ("I get that...", "Interesting point...").

---

## 🛡️ Agent Handover (The "Human Touch")
The system detects when a human intervention is needed:
- **Trigger words:** "manager", "support", "angry", "scam".
- **Sentiment analysis:** Detecting frustration or high-value leads.
- **Unknown intents:** When self-confidence score drops below 0.7.

---

## 🔍 Validation Checklist
- [ ] Does the response look like a block of text or a conversation?
- [ ] Are the delays realistic for the message length?
- [ ] Is the persona consistent with previous messages?
- [ ] Are Telegram-specific features (stickers, reactions) utilized?
