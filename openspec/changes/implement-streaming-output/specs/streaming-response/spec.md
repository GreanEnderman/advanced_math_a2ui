## ADDED Requirements

### Requirement: SSE streaming endpoint
The system SHALL provide a Server-Sent Events (SSE) endpoint at `/api/chat/stream` that streams LLM responses chunk by chunk.

#### Scenario: Successful streaming response
- **WHEN** client sends POST request to `/api/chat/stream` with message content
- **THEN** system responds with `Content-Type: text/event-stream`
- **AND** system streams response chunks as they arrive from LLM API
- **AND** each chunk is formatted as SSE data line with `data:` prefix
- **AND** system sends final event with `done: true` flag

#### Scenario: Invalid request format
- **WHEN** client sends request with missing required fields
- **THEN** system responds with HTTP 400 status code
- **AND** system returns error message explaining the validation failure

### Requirement: Chunk format and structure
Each streamed chunk SHALL follow a consistent JSON format with content and metadata fields.

#### Scenario: Text chunk streaming
- **WHEN** LLM API returns a text chunk
- **THEN** system sends SSE event with JSON structure: `{"type": "chunk", "content": "<text>"}`
- **AND** content field contains the raw text from LLM

#### Scenario: Completion event
- **WHEN** LLM API completes the response
- **THEN** system sends final SSE event: `{"type": "done", "done": true}`
- **AND** system optionally includes sources if available: `{"type": "done", "sources": [...], "done": true}`

#### Scenario: Error event
- **WHEN** an error occurs during streaming
- **THEN** system sends error event: `{"type": "error", "message": "<error description>"}`
- **AND** system closes the SSE connection

### Requirement: LLM API integration
The streaming service SHALL integrate with the LLM API using streaming mode when available.

#### Scenario: OpenAI-compatible API streaming
- **WHEN** using relay API provider with streaming support
- **THEN** system sets `stream: true` in API request body
- **AND** system processes SSE events from LLM API
- **AND** system forwards delta content chunks to client

#### Scenario: Non-streaming API fallback
- **WHEN** LLM API does not support streaming
- **THEN** system falls back to standard request-response mode
- **AND** system simulates streaming by breaking response into chunks
- **OR** system returns complete response in a single event

### Requirement: Connection management
The system SHALL properly manage SSE connections including timeouts and cleanup.

#### Scenario: Client disconnects mid-stream
- **WHEN** client closes connection or network interruption occurs
- **THEN** system detects disconnect and cancels LLM API request
- **AND** system cleans up resources associated with the request

#### Scenario: Request timeout
- **WHEN** LLM API does not respond within timeout period
- **THEN** system sends error event to client
- **AND** system closes SSE connection gracefully
- **AND** timeout duration is configurable (default: 120 seconds)

### Requirement: Backward compatibility
The system SHALL maintain the existing `/api/chat` endpoint for non-streaming requests.

#### Scenario: Traditional endpoint still works
- **WHEN** client sends POST request to `/api/chat` (non-streaming endpoint)
- **THEN** system responds with complete response in single HTTP response
- **AND** response format remains unchanged: `{"answer": "...", "sources": [...]}`
- **AND** existing functionality is preserved

#### Scenario: Client can choose streaming or non-streaming
- **WHEN** client needs to support environments without SSE support
- **THEN** client can use `/api/chat` endpoint as fallback
- **AND** both endpoints return equivalent content (just different delivery mode)
