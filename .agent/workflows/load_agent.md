---
description: Load a specific agent persona from the core/agents directory.
---

1. List the available agents to the user.
   - Run `ls core/agents/*.mdc` to see available agents.
2. Ask the user which agent they want to load if it's not specified in their request.
3. Read the content of the selected agent file using `view_file`.
   - Example: `view_file core/agents/work-assistant.mdc`
4. Inform the user that the agent has been loaded and you are ready to assist with that persona.
