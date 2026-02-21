## 1. Backend - Streaming Endpoint

- [x] 1.1 Add SSE models and types for streaming response format
- [x] 1.2 Create `/api/chat/stream` endpoint in `backend/app/api/chat.py`
- [x] 1.3 Implement SSE event formatting helper functions
- [x] 1.4 Add timeout and error handling middleware for streaming
- [x] 1.5 Update API router to register new streaming endpoint

## 2. Backend - LLM Streaming Integration

- [x] 2.1 Modify `rag_service.py` to detect streaming support from LLM provider
- [x] 2.2 Implement streaming mode for OpenAI-compatible relay API
- [x] 2.3 Add simulated streaming for non-streaming LLM APIs (chunk splitting)
- [x] 2.4 Implement connection cleanup on client disconnect
- [x] 2.5 Add streaming-specific error handling and logging
- [ ] 2.6 Test streaming with actual LLM API provider

## 3. Frontend - API Layer

- [x] 3.1 Add `streamingSendMessage()` function to `production-frontend/src/api/chat.js`
- [x] 3.2 Implement fetch() with ReadableStream for SSE consumption
- [x] 3.3 Add SSE event parser (chunk, done, error event types)
- [x] 3.4 Implement retry logic with exponential backoff
- [x] 3.5 Add browser capability detection for streaming support
- [x] 3.6 Create fallback mechanism to non-streaming endpoint

## 4. Frontend - State Management

- [x] 4.1 Add streaming state fields to `production-frontend/src/stores/chat.js`
- [x] 4.2 Implement `startStreamingMessage()` action
- [x] 4.3 Implement `appendStreamingContent()` action for incremental updates
- [x] 4.4 Implement `completeStreamingMessage()` action for finalization
- [x] 4.5 Add `stopStreaming()` action for cancellation
- [x] 4.6 Add `handleStreamingError()` action with fallback logic
- [x] 4.7 Update localStorage persistence for streaming messages

## 5. Frontend - Formula Streaming Renderer

- [x] 5.1 Create `streamingFormulaRenderer.js` utility class
- [x] 5.2 Implement formula state machine (NORMAL, INLINE_MATH, BLOCK_MATH)
- [x] 5.3 Add delimiter detection logic (`$`, `$$`, escaped variants)
- [x] 5.4 Implement incremental formula buffer reconstruction
- [x] 5.5 Add placeholder rendering for incomplete formulas (gray text/code style)
- [x] 5.6 Implement KaTeX rendering trigger on formula completion
- [x] 5.7 Add formula rendering error handling with fallback display
- [x] 5.8 Implement debouncing for rapid formula completions
- [x] 5.9 Add rendered formula cache (key: formula hash)
- [x] 5.10 Integrate with existing `renderMarkdown()` function

## 6. Frontend - UI Components

- [x] 6.1 Modify `MessageItem.vue` to support incremental content updates
- [x] 6.2 Add streaming indicator (typing animation/pulsing icon)
- [ ] 6.3 Implement smooth auto-scroll during streaming
- [ ] 6.4 Add fade-in animation for newly rendered formulas
- [x] 6.5 Create "Stop Generation" button component
- [ ] 6.6 Add error message display with "Regenerate" option
- [x] 6.7 Update InputBox to show/hide Stop button based on state
- [ ] 6.8 Implement scroll position preservation during formula renders

## 7. Frontend - Integration and Polish

- [x] 7.1 Wire up streaming API calls in chat store actions
- [x] 7.2 Add feature flag for streaming (enable/disable toggle)
- [x] 7.3 Implement auto-fallback on streaming failure
- [ ] 7.4 Add connection timeout handling with user notification
- [ ] 7.5 Test "Stop Generation" cancels backend request properly
- [ ] 7.6 Ensure non-streaming endpoint still works (regression test)

## 8. Testing - Backend

- [ ] 8.1 Test streaming endpoint with curl/PostScript
- [ ] 8.2 Verify SSE event format (chunk, done, error)
- [ ] 8.3 Test timeout handling (LLM doesn't respond)
- [ ] 8.4 Test client disconnect scenarios
- [ ] 8.5 Test non-streaming LLM API fallback
- [ ] 8.6 Verify `/api/chat` endpoint still works (backward compatibility)
- [ ] 8.7 Load test with concurrent streaming connections

## 9. Testing - Frontend

- [ ] 9.1 Test streaming with pure text messages
- [ ] 9.2 Test streaming with inline formulas (`$E=mc^2$`)
- [ ] 9.3 Test streaming with block formulas (`$$\int_0^\infty$$`)
- [ ] 9.4 Test mixed content (text + formulas + markdown)
- [ ] 9.5 Test incomplete formula detection and placeholder display
- [ ] 9.6 Test formula completion triggers KaTeX render
- [ ] 9.7 Test network interruption scenarios
- [ ] 9.8 Test browser compatibility (Chrome, Firefox, Safari, Edge)
- [ ] 9.9 Test mobile responsive behavior
- [ ] 9.10 Test Stop Generation button functionality
- [ ] 9.11 Test fallback to non-streaming mode
- [ ] 9.12 Performance test (large messages with many formulas)

## 10. Testing - Edge Cases

- [ ] 10.1 Test formula delimiters split across chunks
- [ ] 10.2 Test escaped delimiters (`\$`, `\\\$`)
- [ ] 10.3 Test invalid LaTeX syntax in formulas
- [ ] 10.4 Test rapid chunk arrival (high frequency)
- [ ] 10.5 Test very long single formula
- [ ] 10.6 Test many formulas in one message
- [ ] 10.7 Test special characters in formulas
- [ ] 10.8 Test markdown formatting around formulas

## 11. Documentation and Cleanup

- [ ] 11.1 Add API documentation for `/api/chat/stream` endpoint
- [ ] 11.2 Document streaming formula renderer usage
- [ ] 11.3 Add code comments for state machine logic
- [ ] 11.4 Update README with streaming feature description
- [ ] 11.5 Add browser compatibility notes
- [ ] 11.6 Create user guide for "Stop Generation" feature
- [ ] 11.7 Clean up debug logging and console outputs

## 12. Performance Optimization

- [ ] 12.1 Profile and optimize formula rendering performance
- [ ] 12.2 Implement requestAnimationFrame batching for DOM updates
- [ ] 12.3 Add debouncing to markdown re-renders
- [ ] 12.4 Optimize formula cache size and eviction policy
- [ ] 12.5 Test memory usage for long streaming sessions
- [ ] 12.6 Add performance metrics collection (optional)

## 13. Deployment Preparation

- [ ] 13.1 Add environment variable for streaming feature flag
- [ ] 13.2 Configure timeout settings in production config
- [ ] 13.3 Set up monitoring for streaming errors and fallback rates
- [ ] 13.4 Prepare rollback plan (disable streaming via config)
- [ ] 13.5 Test staging deployment with streaming enabled
- [ ] 13.6 Gradual rollout plan (10% → 50% → 100%)
