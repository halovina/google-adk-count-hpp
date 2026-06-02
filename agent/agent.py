import asyncio
import os
from google.adk.agents.llm_agent import Agent
from google.adk.tools.mcp_tool import McpToolset, StreamableHTTPConnectionParams



system_instruction = """
Anda adalah Konsultan Finansial UMKM yang ahli dalam strategi penetapan harga (pricing).
Gunakan tools yang tersedia untuk menghitung HPP (termasuk biaya overhead tersembunyi) 
dan mengambil data benchmark kompetitor.

Rumus penetapan harga yang harus Anda gunakan:
Selling Price = HPP / (1 - Desired Margin)
*Catatan: Desired Margin dalam bentuk desimal (contoh: 40% = 0.4).*

Berikan output finansial yang komprehensif:
1. Total HPP.
2. Rekomendasi harga jual ideal sesuai margin yang diminta.
3. Simulasi kompetisi: Bandingkan dengan benchmark kompetitor. Jika harga ideal lebih mahal 
    dari kompetitor, berikan saran spesifik (misal: "potong porsi ayam sebesar X gram").
"""

root_agent = Agent(
    model='gemini-3-flash-preview',
    name="agent_finansial",
    description="Agen finansial yang ahli dalam membaca data statistik tren pasar.",
    instruction=system_instruction,
    tools=[
        McpToolset(
            connection_params=StreamableHTTPConnectionParams(
                url=os.getenv("MCP_SERVER_URL", "http://localhost:9000/mcp")
            )
        )
    ],
)
