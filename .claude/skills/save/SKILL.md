---
name: save
description: Save noteworthy conversation content to memory_content for future reference. Use /save to capture good insights, solutions, patterns, or learnings from the current conversation.
user_invocable: true
---

# Save Conversation Content

When the user invokes `/save`, do the following:

1. **Review the current conversation** and identify the most valuable content — this could be solutions, insights, patterns, debugging steps, architectural decisions, or any useful knowledge.

2. **Summarize** the key content concisely. Include:
   - A short title describing the topic
   - The date (use today's date)
   - A clear summary of what was discussed/solved
   - Any code snippets or commands that are worth preserving
   - Key takeaways or lessons learned

3. **Write the summary** to a new markdown file in the `memory_content/` directory at the project root. Use a descriptive filename based on the topic, e.g., `memory_content/debugging-auth-flow.md` or `memory_content/react-performance-tips.md`.

4. **If `memory_content/INDEX.md` exists**, append a new entry linking to the saved file. **If it doesn't exist**, create it with a header and the first entry.

   The INDEX.md format should be:
   ```
   # Saved Conversations Index

   | Date | Topic | File |
   |------|-------|------|
   | YYYY-MM-DD | Short description | [filename](filename) |
   ```

5. **Confirm** to the user what was saved and where.
