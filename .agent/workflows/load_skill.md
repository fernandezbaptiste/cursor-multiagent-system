---
description: Load a specific skill from the skills/ directory.
---

1. List the available skills to the user.
   - Run `find skills -name "SKILL.md"` to see available skills.
2. Ask the user which skill they want to load if it's not specified in their request.
3. Read the content of the selected skill file using `view_file`.
   - Example: `view_file skills/backend/fastapi/SKILL.md`
4. Inform the user that the skill has been loaded.
