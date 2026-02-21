## ADDED Requirements

### Requirement: Incomplete formula detection
The system SHALL detect incomplete LaTeX formulas during streaming and delay rendering until complete.

#### Scenario: Detect unclosed inline formula
- **WHEN** streaming content contains `$` without closing `$`
- **THEN** system identifies the formula as incomplete
- **AND** system displays raw LaTeX text with plain formatting
- **AND** system does not invoke KaTeX rendering

#### Scenario: Detect unclosed block formula
- **WHEN** streaming content contains `$$` without closing `$$`
- **THEN** system identifies the formula as incomplete
- **AND** system displays raw LaTeX text with monospace font
- **AND** system reserves vertical space for block formula

#### Scenario: Formula completion detection
- **WHEN** closing `$` or `$$` arrives via streaming
- **THEN** system marks the formula as complete
- **AND** system triggers KaTeX rendering for that formula
- **AND** system replaces raw text with rendered HTML

### Requirement: Formula placeholder rendering
The system SHALL render incomplete formulas with clear visual distinction.

#### Scenario: Display incomplete inline formula
- **WHEN** formula `$E = mc` is incomplete (missing closing `$`)
- **THEN** system displays with light gray background or border
- **AND** system uses monospace font for LaTeX code
- **AND** system adds visual indicator (e.g., subtle animation or opacity)

#### Scenario: Display incomplete block formula
- **WHEN** block formula `$$\int_0^\infty` is incomplete
- **THEN** system displays in code-like block with distinct background
- **AND** system shows placeholder label like "渲染中..." or "Rendering..."
- **AND** system maintains proper line breaks and spacing

### Requirement: Streaming formula reconstruction
The system SHALL accumulate formula content chunk by chunk until completion.

#### Scenario: Build formula incrementally
- **WHEN** formula arrives in chunks: `$E = `, `m`, `c^2$`
- **THEN** system concatenates chunks to form `$E = mc^2$`
- **AND** system displays incremental raw text
- **AND** system triggers rendering only when closing `$` is detected

#### Scenario: Handle multiple incomplete formulas
- **WHEN** content contains multiple incomplete formulas
- **THEN** system tracks each formula independently
- **AND** system renders each formula as it completes
- **AND** system maintains correct order of formulas

### Requirement: Formula parsing during streaming
The system SHALL parse and render formulas efficiently as content streams in.

#### Scenario: Re-render only completed formulas
- **WHEN** a new formula completes while other formulas exist
- **THEN** system renders only the newly completed formula
- **AND** system does not re-render already-rendered formulas
- **AND** system updates only the affected DOM element

#### Scenario: Partial formula in chunk boundary
- **WHEN** chunk splits formula boundary (e.g., `$E = mc|` then `^2$`)
- **THEN** system correctly handles boundary detection
- **AND** system does not treat partial `$` as complete delimiter
- **AND** system reconstructs formula across chunks correctly

### Requirement: Error handling for malformed formulas
The system SHALL gracefully handle formula rendering errors during streaming.

#### Scenario: Invalid LaTeX syntax
- **WHEN** completed formula contains invalid LaTeX (e.g., `$\invalid{}``)
- **THEN** KaTeX rendering fails gracefully with `throwOnError: false`
- **AND** system displays raw LaTeX text with error indicator
- **AND** system does not crash or interrupt streaming

#### Scenario: Formula completion but rendering fails
- **WHEN** formula appears complete but KaTeX cannot parse it
- **THEN** system shows error styling (e.g., red border or background)
- **AND** system keeps raw LaTeX text visible
- **AND** system allows streaming to continue for remaining content

### Requirement: Performance optimization
The system SHALL optimize formula rendering performance during high-frequency streaming.

#### Scenario: Debounce rapid formula completions
- **WHEN** multiple formulas complete within short time window (e.g., < 100ms)
- **THEN** system batches KaTeX rendering operations
- **AND** system uses requestAnimationFrame or similar for smooth rendering
- **AND** system prevents UI blocking from excessive KaTeX calls

#### Scenario: Cache rendered formulas
- **WHEN** identical formula appears multiple times
- **THEN** system can cache rendered output to avoid redundant computation
- **AND** cache key is based on formula LaTeX source
- **AND** system invalidates cache appropriately

### Requirement: Visual polish and transitions
The system SHALL provide smooth visual transitions when formulas render.

#### Scenario: Fade in rendered formula
- **WHEN** formula completes and KaTeX renders
- **THEN** system applies subtle fade-in animation (e.g., 200-300ms)
- **AND** animation does not interfere with scrolling
- **AND** animation feels natural and not distracting

#### Scenario: Maintain scroll position during render
- **WHEN** formula rendering causes layout shift
- **THEN** system minimizes content reflow
- **AND** system adjusts scroll position if needed
- **AND** user reading position is preserved

### Requirement: Integration with markdown rendering
The system SHALL integrate formula streaming with existing markdown rendering pipeline.

#### Scenario: Formula within markdown context
- **WHEN** formula appears within markdown formatting (e.g., bold, lists)
- **THEN** system preserves markdown structure around formula
- **AND** system applies markdown rendering to non-formula text
- **AND** system does not let formula parsing interfere with markdown parsing

#### Scenario: Mixed content streaming
- **WHEN** content contains interleaved text, formulas, and markdown
- **THEN** system processes all formats correctly
- **AND** system applies appropriate rendering for each content type
- **AND** final rendering matches non-streaming output quality
