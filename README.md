<a href="https://www.asahilamasherpa.com"><img src="assets/banner.svg" alt="Asahi Lama Sherpa. I build AI products and measure whether they work." width="100%"></a>

Computer science and math at Mississippi State, graduating May 2027.<br>
**Looking for full-time AI engineer and forward deployed engineer roles.**

[Portfolio](https://www.asahilamasherpa.com) · [LinkedIn](https://www.linkedin.com/in/asahi-lama-sherpa/) · [doc.asahi24@gmail.com](mailto:doc.asahi24@gmail.com)

## Try these now

### NotADegen: ask Claude about my soccer forecasts

<a href="https://github.com/Sherap24/NotADegen"><img src="https://raw.githubusercontent.com/Sherap24/NotADegen/main/docs/img/mcp-session.gif" alt="Replay of a Claude Code session: Claude calls the NotADegen server and answers with a record ID" width="640"></a>

Premier League forecasts, published before kickoff in a tamper-evident record. An MCP server lets Claude look them up and cite the exact entry. On the project's own 20-question test, Claude got all 20 right in one run, including 7 it had to refuse.

<!-- forecast starts -->
> **Next forecast: Brighton & Hove Albion v Manchester United**, 2 Jan 2027, 12:30 UTC  
> Brighton & Hove Albion 54% · Draw 25% · Manchester United 22%
<!-- forecast ends -->

<sub>Football data provided by the Football-Data.org API.</sub>

[Live forecasts](https://www.asahilamasherpa.com/notadegen/live) · [Code](https://github.com/Sherap24/NotADegen) · `Python` `MCP` `DuckDB` `GitHub Actions`

<details>
<summary>Ask it yourself in Claude Code</summary>

You need [uv](https://docs.astral.sh/uv/getting-started/installation/). [Read the script](https://github.com/Sherap24/NotADegen/blob/main/mcp_server/server.py) first, because it runs on your computer.

```bash
claude mcp add notadegen -- uv run https://raw.githubusercontent.com/Sherap24/NotADegen/main/mcp_server/server.py
```

</details>

### Jutsunami Online: a hand-sign duel on your webcam

<a href="https://jutsunami.playa.workers.dev/?demo=1"><img src="https://raw.githubusercontent.com/Sherap24/Jutsunami-Online/main/docs/media/gameplay.gif" alt="Two cartoon fighters trade hits in a Jutsunami Online duel" width="640"></a><br>
<sub>Highlights from a local match, with signs entered from the keyboard.</sub>

Two players race through the same hand signs. Tracking runs in the browser, and each match gets its own Cloudflare Durable Object. No friend around? Fight the bot.

[Watch the demo, no webcam needed](https://jutsunami.playa.workers.dev/?demo=1) · [Play](https://jutsunami.playa.workers.dev/) · [Code](https://github.com/Sherap24/Jutsunami-Online) · `TypeScript` `React` `MediaPipe` `WebSockets`

## Also built

**[Airball](https://github.com/Sherap24/All-Net-AI)** turns a phone video of a basketball session into a list of shots. On the three clips I built it with, it found all 19 shots, called 14 correctly and marked the other 5 uncertain. New courts are next.<br>
`Python` `FastAPI` `React Native` `RF-DETR` `Docker`

**[Construction activity recognition](https://github.com/Sherap24/rula-worker-activity)** scored 94% on people it had never seen, then 20% on 10 of my own phone clips. The write-up shows both numbers and what I found when I looked into the drop.<br>
`Python` `MediaPipe` `scikit-learn`

**[Jutsunami](https://github.com/Sherap24/Jutsunami)** is the desktop original: make a hand sign, and two live clones copy you.<br>
`Python` `OpenCV` `MediaPipe`

---

I build with coding agents: Claude Code, Codex and Cursor. Two-time national debate champion. Too much soccer and anime.
