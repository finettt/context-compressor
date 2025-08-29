from fastapi import APIRouter, Request

from src.client.main import compress_conservation

router = APIRouter()


@router.post("/chat/completion")
async def compress_context(request: Request) -> dict[str, str]:
    data = await request.json()
    messages = data.get("messages", [])
    compressed_content = compress_conservation(messages)
    return {
        "content": compressed_content,
        "message": "Now, you can use this message instead of previous history",
    }
