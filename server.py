"""
orbit-studio-145 — FastAPI skeleton with MCP endpoint

AutoClip alternative — local-first AI clipping & MCP server, zero subscriptions.
"""

from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(
    title="orbit-studio-145",
    description="AutoClip — local-first AI clipping & MCP server",
    version="0.1.0",
)


@app.get("/health", tags=["health"])
async def health() -> JSONResponse:
    """Health check endpoint."""
    return JSONResponse({"status": "ok", "version": "0.1.0"}, status_code=200)


@app.get("/status", tags=["mcp"])
async def mcp_status() -> JSONResponse:
    """MCP status endpoint — returns JSON status for plugin consumers."""
    return JSONResponse(
        {
            "status": "running",
            "service": "orbit-studio-145",
            "version": "0.1.0",
            "endpoints": ["/health", "/status", "/capabilities"],
        },
        status_code=200,
    )


@app.get("/capabilities", tags=["mcp"])
async def mcp_capabilities() -> JSONResponse:
    """MCP capabilities endpoint — lists supported capabilities for plugin consumers."""
    return JSONResponse(
        {
            "capabilities": [
                "clip_playback",
                "frame_analysis",
                "audio_transcription",
                "export_formats",
            ],
            "service": "orbit-studio-145",
            "version": "0.1.0",
        },
        status_code=200,
    )


@app.get("/", tags=["root"])
async def root() -> JSONResponse:
    """Root endpoint with basic info."""
    return JSONResponse(
        {
            "name": "orbit-studio-145",
            "description": "AutoClip — local-first AI clipping & MCP server",
            "version": "0.1.0",
        },
        status_code=200,
    )
