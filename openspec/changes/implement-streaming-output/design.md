## Context

### Current State

The system currently uses a traditional request-response pattern:
- **Frontend**: Vue 3 + Pinia, axios for HTTP calls, waits for complete response before rendering
- **Backend**: FastAPI, single `/api/chat` endpoint, calls LLM API with httpx in non-streaming mode
- **Rendering**: markdown-it + KaTeX with placeholder protection mechanism for formulas

The chat flow:
1. User sends message → `POST /api/chat`
2. Backend processes with RAG → calls LLM API
3. Backend returns complete response in one JSON: `{answer, sources}`
4. Frontend renders entire message at once with `renderMarkdown()`

### Problem

Users experience 10-30 second delays for long mathematical explanations with no visual feedback, creating anxiety and poor UX.

### Constraints

- **Backward Compatibility**: Must keep existing `/api/chat` endpoint functional
- **LLM API Limitations**: Not all providers support streaming (e.g., Gemini official API varies)
- **Formula Rendering Complexity**: KaTeX requires complete LaTeX strings, partial formulas fail
- **Performance**: High-frequency chunk updates shouldn't block UI
- **Browser Support**: EventSource has limitations (no POST body, no custom headers), fetch streams are alternative

## Goals / Non-Goals

**Goals:**
- Implement SSE streaming endpoint `/api/chat/stream` for real-time response delivery
- Frontend displays text chunks as they arrive (typewriter effect)
- Detect and delay rendering of incomplete LaTeX formulas until closing delimiter received
- Maintain graceful fallback to non-streaming mode when SSE unavailable or fails
- Preserve all existing functionality (RAG, sources, modes, etc.)

**Non-Goals:**
- WebSocket implementation (SSE is sufficient for unidirectional streaming)
- Real-time collaborative features
- Modifying RAG retrieval logic (only affects LLM response delivery)
- Changing the formula syntax ($/$$ delimiters remain)
- Optimizing LLM generation speed (only improves perceived speed via streaming)

## Decisions

### 1. Use Server-Sent Events (SSE) over WebSocket

**Choice**: SSE for server → client streaming

**Rationale**:
- SSE is simpler for unidirectional streaming (client only reads)
- Built-in reconnection support in browsers
- Standard HTTP, no additional infrastructure
- Lower overhead than WebSocket for our use case

**Trade-off**: Cannot handle client → server communication during streaming (but `/api/chat/stream` can accept initial POST payload)

**Alternatives Considered**:
- WebSocket: Overkill, bidirectional capability not needed
- Chunked Transfer Encoding: Less control over event structure, harder to signal completion

### 2. Frontend fetch() with ReadableStream over EventSource

**Choice**: Use `fetch()` with `ReadableStream` instead of `EventSource`

**Rationale**:
- EventSource doesn't support POST requests (we need to send message body)
- EventSource doesn't allow custom headers (may need Authorization later)
- `fetch()` streams provide more control and flexibility
- Can send POST request with body and read response as stream

**Implementation**:
```javascript
const response = await fetch('/api/chat/stream', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({message, use_rag, mode})
})

const reader = response.body.getReader()
const decoder = new TextDecoder()

while (true) {
  const {done, value} = await reader.read()
  if (done) break
  const chunk = decoder.decode(value)
  // Parse SSE format and process
}
```

**Alternative**: EventSource with GET request + query params - rejected due to URL length limits and message content size.

### 3. Formula State Machine for Streaming

**Choice**: Implement a state machine to track formula completion status

**Rationale**:
- Need to track unclosed `$` and `$$` delimiters across chunks
- Must differentiate between: text mode, inline formula mode, block formula mode
- Allows rendering only complete formulas while showing raw text for incomplete

**State Machine Design**:
```
States:
- NORMAL: Rendering regular text/markdown
- INLINE_MATH: Inside $...$, waiting for closing $
- BLOCK_MATH: Inside $$...$$, waiting for closing $$

Transitions:
NORMAL → INLINE_MATH:   Detect $ not followed by $
NORMAL → BLOCK_MATH:    Detect $$
INLINE_MATH → NORMAL:   Detect closing $
BLOCK_MATH → NORMAL:    Detect closing $$
```

**Implementation**: Create a utility `streamingFormulaRenderer` class that:
- Buffers incoming chunks
- Tracks current state
- Emits renderable segments (complete text, complete formula, or pending formula)

### 4. Backward Compatibility Strategy

**Choice**: Keep `/api/chat` unchanged, add `/api/chat/stream` as new endpoint

**Rationale**:
- Zero risk to existing functionality
- Easy A/B testing between streaming and non-streaming
- Simple fallback if streaming fails

**Frontend Strategy**:
- Add `useStreaming` flag in chat store (default: true)
- Attempt `/api/chat/stream` first
- On failure (404, timeout, browser incompatibility), fall back to `/api/chat`

### 5. Backend Streaming Implementation

**Choice**: Use FastAPI's `StreamingResponse` with async generator

**Rationale**:
- Native async support in FastAPI
- LLM API providers (OpenAI-compatible) return streaming responses
- Async generator allows transforming LLM chunks to SSE format

**Implementation Pattern**:
```python
async def stream_chat_response(request: ChatRequest):
    async def generate():
        async for chunk in llm_api.stream(...):
            sse_event = f"data: {json.dumps({'type': 'chunk', 'content': chunk})}\n\n"
            yield sse_event
        yield f"data: {json.dumps({'type': 'done', 'done': True})}\n\n"

    return StreamingResponse(generate(), media_type="text/event-stream")
```

**LLM API Integration**:
- For relay API (OpenAI-compatible): Set `stream=True`, process SSE events
- For Gemini official (if no streaming): Simulate by splitting response into word chunks
- Timeout and error handling with try/except blocks

### 6. Markdown + Formula Rendering Order

**Choice**: Defer markdown rendering until streaming complete, but render formulas progressively

**Rationale**:
- Markdown parsing on partial content causes issues (e.g., unclosed `**`, tables)
- Complete formulas can be rendered immediately as they finish
- Final markdown parse on complete content ensures correctness

**Rendering Pipeline** (per message during streaming):
1. Incoming chunk → append to message buffer
2. Detect newly completed formulas (state machine)
3. Render new formulas with KaTeX → replace placeholders
4. Display raw text for incomplete formulas
5. On `done` event → parse entire buffer with markdown-it, replace rendered formulas
6. Update DOM with final rendered HTML

**Performance Optimization**:
- Debounce markdown re-render (don't re-render on every chunk)
- Use `requestAnimationFrame` to batch DOM updates
- Cache KaTeX rendered output by formula hash

## Risks / Trade-offs

### Risk 1: LLM API Does Not Support Streaming

**Impact**: High - core feature unavailable

**Mitigation**:
- Detect streaming support via configuration or API probe
- If unavailable, simulate streaming by breaking response into chunks (e.g., every 5 words)
- Provide clear UI indication of "simulated streaming" mode

### Risk 2: Formula State Machine Complexity

**Impact**: Medium - could introduce bugs with edge cases

**Mitigation**:
- Comprehensive unit tests for state machine (test all transitions)
- Handle escaped delimiters (`\$`, `\\\$`) correctly
- Add logging for debugging state transitions
- Consider using proven parser library instead of custom state machine

### Risk 3: Performance Degradation from Frequent DOM Updates

**Impact**: Medium - UI lag or freezing

**Mitigation**:
- Use Vue's `requestAnimationFrame` batching
- Debounce markdown re-renders (max once per 100ms)
- Use virtual scrolling for long message lists
- Limit formula cache size to prevent memory bloat

### Risk 4: Browser Compatibility for Fetch Streams

**Impact**: Low - most modern browsers supported

**Mitigation**:
- Check for `ReadableStream` support before attempting
- Fallback to EventSource if available
- Final fallback to non-streaming `/api/chat`
- Document supported browsers (Chrome 43+, Firefox 65+, Safari 10.1+)

### Risk 5: Network Interruption During Streaming

**Impact**: Medium - partial message displayed, user confused

**Mitigation**:
- Clear error message: "连接中断，点击重新生成"
- Offer "Regenerate" button on failed messages
- Save partial content to allow "Resume from last chunk" (optional enhancement)
- Automatic retry with exponential backoff (max 3 attempts)

## Migration Plan

### Phase 1: Backend Implementation (1-2 days)
1. Add `/api/chat/stream` endpoint to `backend/app/api/chat.py`
2. Modify `rag_service.py` to support streaming mode
3. Implement LLM API streaming integration
4. Add error handling and timeout logic
5. Test with curl/PostScript for SSE correctness

### Phase 2: Frontend Streaming Infrastructure (1-2 days)
1. Add `streamingAPI` module in `production-frontend/src/api/chat.js`
2. Update `chat.js` store to handle streaming messages
3. Modify `MessageItem.vue` to support incremental updates
4. Add loading/typing indicators
5. Implement fallback to non-streaming mode

### Phase 3: Formula Streaming Renderer (2-3 days)
1. Create `streamingFormulaRenderer.js` utility class
2. Implement state machine for delimiter tracking
3. Add placeholder rendering for incomplete formulas
4. Integrate with existing markdown rendering pipeline
5. Add performance optimizations (debouncing, caching)

### Phase 4: Polish and Testing (1-2 days)
1. Add "Stop Generation" button
2. Implement smooth scrolling and animations
3. Test edge cases (long formulas, rapid chunks, network failures)
4. Cross-browser testing
5. Performance profiling and optimization

### Rollback Strategy

If critical issues arise:
1. Frontend: Set `useStreaming: false` in store to disable feature
2. Backend: Keep `/api/chat` endpoint untouched, always available
3. Feature flags: Add environment variable `ENABLE_STREAMING=false`
4. Gradual rollout: Use percentage-based rollout to monitor error rates

## Open Questions

1. **Formula Caching Strategy**: Should we cache formulas globally or per-message? Per-message avoids cache invalidation complexity but doesn't benefit from cross-message duplicates.

2. **Simulated Streaming Chunk Size**: If LLM doesn't support streaming, what's the optimal chunk size? Too small feels artificial, too large defeats the purpose. Default: 5-10 words or 50-100 characters.

3. **Stop Generation Backend Handling**: Should backend actually cancel LLM API request or just stop forwarding to client? Canceling saves API costs but may require cleanup.

4. **Mobile Performance**: Does frequent DOM update significantly impact mobile devices? Need real device testing.

5. **Metrics Collection**: What metrics should we track? (streaming latency, chunk frequency, formula render time, fallback rate)

## Future Enhancements (Out of Scope)

- "Thinking" indicator showing RAG retrieval progress
- Syntax highlighting for code blocks during streaming
- Regeneration from partial messages (continue where stopped)
- Stream history (playback streaming effect)
- Multi-modal streaming (images, audio)
