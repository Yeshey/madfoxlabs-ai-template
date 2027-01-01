# Week 3: Mission Control — Live MCP Superpowers!

Welcome to **MadFoxLabs Mission Control** (`radar.html`)! Today you'll plug **live NASA space superpowers** into your AI agent using **MCPs**, watch the entire **1.4-million-asteroid nebula** light up, hunt & highlight specific asteroids on your radar, and finish by plugging in an **8-Bit Chiptune Music MCP** to compose your own space soundtrack!

## Missions
1. Open **`radar.html`** in your browser (via **Ports → Port 8000 globe icon** or **`Open with Live Server`**) and keep it open — it updates **live**!
2. Start a **New Chat**, say `Hi!`, and pick **`3`**.
3. **Step 1 – Try Without an MCP (The Fail!):** Ask your agent to scan today's sky into `space_data.json` — watch `radar.html` stay **`NO SIGNAL`**.
4. **Step 2 – Install the NASA MCP & Light Up the Whole Sky:** Prompt your agent to detect your IDE/agent (`opencode.json`, `.vscode/mcp.json`, or `.mcp.json`), install `@programcomputer/nasa-mcp-server`, and scan NASA's sky so the entire **~1.4M asteroid nebula** + today's NASA Space Photo light up!
5. **Step 3 – Space Detective Hunts (Highlight Targets!):** Ask your agent to use the NASA MCP to find and **highlight** specific asteroids on your radar:
   - Which asteroid is **closest to Lisbon** right now?
   - Which asteroid is the **closest to Earth today**?
   - Which asteroid is the **biggest** (flying past Earth AND in the whole Solar System)?
   - Which **potentially hazardous** asteroid is closest?
6. **Final Challenge – Chiptune Music MCP:** Ask your agent to auto-install `oscilla-mcp` in the right MCP config for your IDE/agent, compose a retro 8-bit tune saved as `space_song.wav`, and press **Play** right inside `radar.html`!
