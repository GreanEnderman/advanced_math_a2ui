## ADDED Requirements

### Requirement: Stream event handling
The frontend SHALL connect to the SSE endpoint and handle streaming events in real-time.

#### Scenario: Establish SSE connection
- **WHEN** user sends a message
- **THEN** frontend establishes EventSource connection or uses fetch with ReadableStream
- **AND** frontend listens for message events from the streaming endpoint
- **AND** frontend creates a new message object with `role: "assistant"` and empty `content`

#### Scenario: Process chunk events
- **WHEN** frontend receives a chunk event: `{"type": "chunk", "content": "..."}`
- **THEN** frontend appends the content to the current message
- **AND** frontend triggers re-render of the message component
- **AND** frontend scrolls to bottom of message list

#### Scenario: Process done event
- **WHEN** frontend receives done event: `{"type": "done", "done": true}`
- **THEN** frontend marks message as complete
- **AND** frontend includes sources if provided in the event
- **AND** frontend closes SSE connection
- **AND** frontend saves conversation to localStorage

#### Scenario: Process error event
- **WHEN** frontend receives error event: `{"type": "error", "message": "..."}`
- **THEN** frontend displays error message to user
- **AND** frontend closes SSE connection
- **AND** frontend removes incomplete message or marks as failed

### Requirement: Typewriter rendering effect
The frontend SHALL render streaming text with a smooth typewriter animation effect.

#### Scenario: Character-by-character rendering
- **WHEN** new content chunks arrive
- **THEN** frontend appends text to message content
- **AND** rendering happens immediately without artificial delay
- **AND** text appears smoothly as chunks arrive

#### Scenario: Smooth scrolling during streaming
- **WHEN** content grows during streaming
- **THEN** frontend automatically scrolls to keep latest content visible
- **AND** scroll behavior is smooth (not jumpy)
- **AND** auto-scroll stops if user manually scrolls up

### Requirement: Message state management
The frontend SHALL manage message states during streaming process.

#### Scenario: Streaming state indication
- **WHEN** message is being streamed
- **THEN** frontend displays "typing" indicator (e.g., animated dots or pulsing icon)
- **AND** indicator is positioned near the streaming message
- **AND** indicator disappears when streaming completes

#### Scenario: Incremental message updates
- **WHEN** streaming is in progress
- **THEN** message is immediately visible in message list
- **AND** content updates incrementally
- **AND** message component re-renders efficiently on each update

### Requirement: Stop generation control
The frontend SHALL provide ability to stop streaming generation.

#### Scenario: User stops generation
- **WHEN** user clicks "Stop" button during streaming
- **THEN** frontend closes SSE connection
- **AND** frontend sends cancellation request to backend
- **AND** frontend marks message as partially complete
- **AND** "Stop" button is replaced with "Regenerate" option

#### Scenario: Stop button visibility
- **WHEN** streaming is active
- **THEN** "Stop" button is visible in the input area or near the message
- **AND** button is disabled when not streaming
- **AND** button is clearly labeled (e.g., "停止生成")

### Requirement: Fallback to non-streaming mode
The frontend SHALL fall back to non-streaming mode when SSE is not supported or fails.

#### Scenario: SSE not supported
- **WHEN** browser does not support EventSource or fetch streams
- **THEN** frontend automatically uses `/api/chat` endpoint instead
- **AND** user experience remains the same (just without streaming)

#### Scenario: Streaming connection fails
- **WHEN** SSE connection fails (network error, timeout)
- **THEN** frontend shows error message
- **AND** frontend offers option to retry with non-streaming mode
- **AND** frontend gracefully handles the failure without app crash

### Requirement: Loading states
The frontend SHALL provide clear loading states during different phases of streaming.

#### Scenario: Waiting for first chunk
- **WHEN** message is sent but first chunk not yet received
- **THEN** frontend displays loading indicator
- **AND** loading indicator is distinct from streaming indicator
- **AND** indicator shows connection is being established

#### Scenario: Streaming pauses
- **WHEN** there is a delay between chunks (LLM processing)
- **THEN** frontend keeps streaming indicator active
- **AND** frontend does not show timeout warning until configured threshold
- **AND** user sees that generation is still in progress
