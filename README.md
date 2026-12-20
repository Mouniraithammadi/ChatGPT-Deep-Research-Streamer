# 🔎 ChatGPT Deep Research Streamer

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-2EAD33?style=for-the-badge&logo=playwright&logoColor=white)
![Firefox](https://img.shields.io/badge/Firefox-FF7139?style=for-the-badge&logo=firefox&logoColor=white)
![ChatGPT](https://img.shields.io/badge/ChatGPT-412991?style=for-the-badge&logo=openai&logoColor=white)
![Status](https://img.shields.io/badge/Status-Experimental-orange?style=for-the-badge)

### Automate Research. Capture Progress. Collect Sources.

A Python-based automation tool that transforms ChatGPT Deep Research interactions into structured, incremental events using Playwright and browser-based data extraction.

[Overview](#-overview) •
[Architecture](#-system-architecture) •
[Features](#-key-features) •
[Installation](#-installation) •
[Usage](#-usage) •
[Event Format](#-event-format) •
[Roadmap](#-roadmap)

</div>

---

## 📖 Overview

AI-powered research tools can explore multiple sources, analyze information and generate comprehensive reports. However, integrating these interactive research workflows into external applications can be challenging when the information is presented through a dynamic web interface.

**ChatGPT Deep Research Streamer** is an experimental Python project that explores how browser automation can transform an interactive research session into a stream of structured data.

The application uses Playwright to interact with the ChatGPT web interface, submit research requests, monitor visible research activity and progressively capture generated content.

During execution, the application captures three categories of information:

- **Messages** — Newly generated response content.
- **Activity** — Visible research progress and status updates.
- **Resources** — Source URLs discovered during research.

These events are exposed through a Python generator, allowing other applications to process research updates progressively.

The project combines browser automation, dynamic DOM extraction, incremental data processing and state management within a reusable Python class.

> **Project status:** Experimental prototype. The implementation depends on the structure and availability of the ChatGPT web interface and may require maintenance when that interface changes.

---

## 🎯 Project Objectives

The project was developed to explore several engineering challenges associated with automating AI-powered research workflows.

- How can a browser-based research session be controlled programmatically?
- How can generated content be captured while it is still being produced?
- How can repeated content be filtered from a constantly changing web interface?
- How can research progress be separated from the final generated response?
- How can discovered references be collected without repeatedly storing the same URLs?
- How can research events be exposed through a reusable Python interface?

The resulting implementation provides a foundation for experimenting with automated research tools, live monitoring interfaces and structured information collection.

---

## ✨ Key Features

### 🤖 Automated Research Submission

Programmatically submits research prompts through a browser controlled by Playwright.

The application attempts to enable the Deep Research feature and monitor the beginning of the response.

### ⚡ Incremental Response Streaming

Captures newly generated response content while the session is running.

A Python generator yields incremental snapshots that can be consumed immediately by another component.

### 📊 Research Activity Monitoring

Monitors visible research progress information displayed by the web interface.

This allows consuming applications to display available status updates alongside the generated response.

Only information exposed through the visible user interface is collected.

### 🔗 Automated Source Collection

Extracts hyperlinks from the research activity panel and maintains a collection of previously discovered URLs.

Each newly discovered URL is emitted as a resource event.

### 🧹 Content Deduplication

Maintains internal state to reduce repeated content across consecutive browser snapshots.

The implementation tracks previously captured messages, activity text and resource URLs.

### 💬 Interactive Follow-Up Support

Supports multiple research requests and follow-up messages within the same browser session.

### 💾 Persistent Browser Context

Uses a persistent Firefox browser profile to preserve local browser state between executions.

### 📝 Event Logging

Provides console output and local text logging for captured research events.

### 🖥️ Headless and Headed Execution

Supports both visible and background browser execution modes through a configurable constructor parameter.

---

## 🏗️ System Architecture

The application is organized around browser interaction, DOM monitoring, state management and event delivery.

```mermaid
flowchart TB

    A[User Research Prompt] --> B[ChatGPTEventStreamer]

    subgraph Browser["Browser Automation Layer"]
        C[Playwright]
        D[Persistent Firefox Context]
        E[ChatGPT Web Interface]

        C --> D
        D --> E
    end

    B --> C

    subgraph Extraction["DOM Extraction Layer"]
        F[Response Content]
        G[Research Activity]
        H[Source URLs]
    end

    E --> F
    E --> G
    E --> H

    subgraph Processing["Event Processing Layer"]
        I[Message Tracking]
        J[Activity Tracking]
        K[URL Deduplication]
        L[Event Generator]

        I --> L
        J --> L
        K --> L
    end

    F --> I
    G --> J
    H --> K

    L --> M[Python Consumer]
    L --> N[Console Output]
    L --> O[Local Logs]

    style B fill:#3776AB,color:#fff
    style C fill:#2EAD33,color:#fff
    style D fill:#FF7139,color:#fff
    style E fill:#412991,color:#fff
    style L fill:#0969DA,color:#fff
```

### Architecture Components

| Component | Responsibility |
|---|---|
| Browser Controller | Initializes and manages the browser lifecycle |
| Prompt Handler | Submits research requests |
| DOM Monitor | Observes changes in the web interface |
| Message Extractor | Captures newly generated response content |
| Activity Extractor | Collects visible research status updates |
| Resource Collector | Extracts and deduplicates source URLs |
| State Manager | Tracks previously captured information |
| Event Generator | Delivers incremental event dictionaries |
| Logger | Writes captured events to the console and local storage |

---

## 🔄 Research Execution Workflow

The following sequence illustrates the lifecycle of a research request.

```mermaid
sequenceDiagram
    actor User
    participant Streamer as Python Streamer
    participant Browser as Firefox
    participant ChatGPT as ChatGPT Interface
    participant Consumer as Event Consumer

    User->>Streamer: Submit research question
    Streamer->>Browser: Initialize browser context
    Browser->>ChatGPT: Open research interface
    Streamer->>ChatGPT: Submit prompt

    loop While generation is active
        Streamer->>Browser: Read current DOM
        Browser-->>Streamer: Visible content and links

        alt New response content
            Streamer-->>Consumer: Message event
        end

        alt New research activity
            Streamer-->>Consumer: Activity event
        end

        alt New source URL
            Streamer-->>Consumer: Resources event
        end
    end

    Streamer->>Browser: Capture remaining response
    Streamer-->>Consumer: Final content
    Consumer-->>User: Collected research events
```

---

## 🧠 How It Works

### 1. Browser Initialization

The application initializes a synchronous Playwright instance and launches a persistent Firefox browser context.

```python
streamer = ChatGPTEventStreamer(headless=False)

streamer.start_browser()
```

A persistent browser context allows the application to reuse browser state across sessions.

The browser lifecycle is managed by the `ChatGPTEventStreamer` class.

---

### 2. Research Prompt Submission

A research prompt is submitted through the browser interface.

For example:

```python
prompt = """
Research modern data engineering architectures.

Cover the following topics:

- Batch and stream processing
- Apache Kafka
- Apache Spark
- Data lakehouse architectures
- Data orchestration
- Real-world implementation examples

Include reliable references and technical documentation.
"""
```

The application submits the prompt and waits for visible indicators that the response has started.

---

### 3. Dynamic DOM Monitoring

Modern web applications frequently update their content without reloading the entire page.

The streamer periodically inspects the current browser DOM to capture changes.

It monitors three primary elements:

- Generated response content
- Visible research activity
- Hyperlinks associated with research resources

The current implementation uses approximately one-second polling intervals.

This approach produces near-real-time updates through browser observation.

---

### 4. Incremental Content Extraction

During response generation, the web interface may repeatedly expose the entire accumulated response.

For example:

| Observation | Visible Content |
|---|---|
| 1 | `Apache Kafka` |
| 2 | `Apache Kafka is a distributed` |
| 3 | `Apache Kafka is a distributed event streaming platform.` |

Returning every complete observation would introduce duplicated content.

The streamer tracks previously captured text and attempts to extract only newly generated content.

| Event | Incremental Content |
|---|---|
| 1 | `Apache Kafka` |
| 2 | `is a distributed` |
| 3 | `event streaming platform.` |

This reduces redundant data and simplifies incremental processing.

The current implementation uses text comparisons and previously recorded fragments. Content revisions and repeated phrases may still produce imperfect results.

---

### 5. Resource Deduplication

Research sessions may reference the same source multiple times.

The application uses a Python set to track previously discovered URLs.

```python
resources = set()

if href and href not in resources:
    resources.add(href)
```

A newly discovered resource is emitted only when its exact URL has not already been observed.

This provides a lightweight method for filtering duplicate references.

URL normalization and tracking-parameter removal are potential future improvements.

---

### 6. Event Generation

Captured information is grouped into Python dictionaries and delivered through a generator.

```python
if snapshot:
    yield snapshot
```

Each dictionary contains only the categories of information that changed during the current observation.

This enables consuming applications to process partial results throughout the research session.

---

## 📦 Event Format

The application supports three event fields.

| Field | Type | Description |
|---|---|---|
| `message` | `str` | Newly captured response content |
| `activity` | `str` | Newly captured visible research progress |
| `resources` | `list[str]` | Newly discovered resource URLs |

All fields are optional. A snapshot may contain one or more fields.

### Message Event

```json
{
  "message": "Apache Kafka is a distributed event streaming platform."
}
```

### Activity Event

```json
{
  "activity": "Searching for information about distributed streaming architectures."
}
```

### Resources Event

```json
{
  "resources": [
    "https://kafka.apache.org/",
    "https://spark.apache.org/"
  ]
}
```

### Combined Event

```json
{
  "message": "Several architectures support real-time data processing.",
  "activity": "Reviewing technical documentation.",
  "resources": [
    "https://airflow.apache.org/"
  ]
}
```

These examples illustrate the event structure. Actual content depends on the research session and available interface elements.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic and data processing |
| Playwright | Browser automation |
| Firefox | Browser execution environment |
| Python Generators | Incremental event delivery |
| Python Sets | Resource deduplication |
| Python Lists | Message and activity tracking |
| JSON | Structured data representation |
| DOM Extraction | Dynamic content collection |
| File I/O | Local event logging |

---

## 📂 Project Structure

The main application components are organized as follows.

```text
ChatGPT-Deep-Research-Streamer/
│
├── ChatGPTEventStreamer.py    # Browser automation and event streaming
├── requirements.txt           # Python dependencies
├── .gitignore                 # Excluded local files
└── README.md                  # Project documentation
```

Runtime-generated files and directories include:

```text
openai_profile/                # Local persistent browser profile
log.txt                        # Captured research events
```

Browser profiles and research logs should remain local and be excluded from version control.

---

## 🚀 Installation

The following instructions assume a reviewed and sanitized copy of the project.

### Prerequisites

- Python 3.10 or newer recommended
- pip
- Git
- Internet connection
- Authorized access to the required research features

### 1. Clone the Repository

```bash
git clone https://github.com/Mouniraithammadi/ChatGPT-Deep-Research-Streamer.git

cd ChatGPT-Deep-Research-Streamer
```

### 2. Create a Virtual Environment

#### Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

#### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### 3. Install Python Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Install Firefox for Playwright

```bash
python -m playwright install firefox
```

### 5. Browser Configuration

The application supports two browser execution modes.

| Mode | Configuration | Recommended Use |
|---|---|---|
| Headed | `headless=False` | Development and interface inspection |
| Headless | `headless=True` | Background execution in an authorized environment |

The application requires a browser session with access to the relevant features.

Use the project only where browser automation and content collection are permitted.

---

## 💻 Usage

### Basic Research Request

The `ChatGPTEventStreamer` class provides a high-level interface for submitting a request and collecting events.

```python
from ChatGPTEventStreamer import ChatGPTEventStreamer

streamer = ChatGPTEventStreamer(headless=False)

try:
    streamer.start_browser()

    events = streamer.chat(
        "Research the differences between Apache Kafka "
        "and Apache Pulsar. Include technical references."
    )

    for event in events:
        print(event)

finally:
    streamer.close()
```

The `chat()` method collects events during execution and returns them as a list when the operation completes.

---

### Processing Events Incrementally

For applications that require immediate updates, the generator interface can be consumed directly.

```python
from ChatGPTEventStreamer import ChatGPTEventStreamer

streamer = ChatGPTEventStreamer(headless=False)

try:
    streamer.start_browser()

    streamer.send_main_message(
        "Research modern data lakehouse architectures."
    )

    for event in streamer.stream_events():

        if event.get("message"):
            print("MESSAGE:", event["message"])

        if event.get("activity"):
            print("ACTIVITY:", event["activity"])

        if event.get("resources"):
            print("SOURCES:")

            for url in event["resources"]:
                print("-", url)

finally:
    streamer.close()
```

This interface allows consumers to process information as it becomes available.

---

### Exporting Research Events to JSON

Research events can be serialized into a JSON file for later processing.

```python
import json

from ChatGPTEventStreamer import ChatGPTEventStreamer

streamer = ChatGPTEventStreamer(headless=False)

try:
    streamer.start_browser()

    events = streamer.chat(
        "Research real-time data processing frameworks."
    )

    with open(
        "research_events.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            events,
            file,
            ensure_ascii=False,
            indent=4
        )

finally:
    streamer.close()
```

The resulting file can be used for downstream processing, analysis or visualization.

JSON export is implemented by this example consumer.

---

### Collecting Unique Research Sources

The following example extracts a list of references from previously captured events.

```python
resources = set()

for event in events:
    resources.update(event.get("resources", []))

for url in sorted(resources):
    print(url)
```

Example output:

```text
https://airflow.apache.org/
https://kafka.apache.org/
https://spark.apache.org/
```

---

### Building a Research Summary Object

Captured events can be transformed into a structured research record.

```python
def build_research_record(events):

    messages = []
    activities = []
    resources = set()

    for event in events:

        if event.get("message"):
            messages.append(event["message"])

        if event.get("activity"):
            activities.append(event["activity"])

        resources.update(
            event.get("resources", [])
        )

    return {
        "response": " ".join(messages),
        "activities": activities,
        "resources": sorted(resources),
        "statistics": {
            "event_count": len(events),
            "message_count": len(messages),
            "activity_count": len(activities),
            "resource_count": len(resources)
        }
    }
```

Example usage:

```python
import json

record = build_research_record(events)

print(
    json.dumps(
        record,
        indent=4,
        ensure_ascii=False
    )
)
```

Illustrative output:

```json
{
  "response": "Apache Kafka provides distributed event streaming...",
  "activities": [
    "Reviewing technical documentation",
    "Comparing streaming architectures"
  ],
  "resources": [
    "https://kafka.apache.org/",
    "https://spark.apache.org/"
  ],
  "statistics": {
    "event_count": 8,
    "message_count": 5,
    "activity_count": 2,
    "resource_count": 2
  }
}
```

---

## 📘 Python API Reference

### `ChatGPTEventStreamer`

Main class responsible for browser management, content extraction and event streaming.

```python
ChatGPTEventStreamer(headless=False)
```

### Constructor Parameters

| Parameter | Type | Default | Description |
|---|---|---|---|
| `headless` | `bool` | `False` | Controls browser visibility |

### Public Methods

| Method | Description | Return |
|---|---|---|
| `start_browser(setup=False)` | Initializes the browser context | `None` |
| `send_main_message(text)` | Submits a research request | `None` |
| `stream_events()` | Yields incremental snapshots | Generator |
| `chat(msg)` | Submits a request and collects events | `list` |
| `get_new_activity_text(text)` | Filters previously captured activity | `str` |
| `get_new_article_text(text)` | Filters previously captured messages | `str` |
| `close()` | Releases browser resources | `None` |

### Internal State

| Attribute | Purpose |
|---|---|
| `self.playwright` | Active Playwright instance |
| `self.page` | Current browser page |
| `self._seen_message` | Previously observed response text |
| `self._seen_activity` | Previously observed activity content |
| `self._resources` | Previously discovered URLs |
| `self.messages` | Captured message fragments |
| `self.stream` | Captured activity fragments |

---

## 📊 Example Research Use Case

The original demonstration explores academic research assistance for engineering students preparing a **Projet de Fin d'Études (PFE)** report.

### Research Objective

Collect reliable guidance, templates and references for writing a professional engineering graduation report.

### Example Prompt

```text
Research best practices for writing a high-quality
engineering graduation report.

Cover the following sections:

- Abstract
- Introduction
- Literature review
- Methodology
- Results
- Discussion
- Conclusion
- References
- Appendices

Include academic writing recommendations,
report templates and references from reputable
universities and engineering institutions.

Prioritize English and French resources.
```

### Intended Output

The application can collect available research information throughout the session.

| Information | Potential Application |
|---|---|
| Generated response | Research summary |
| Activity updates | Progress monitoring |
| University references | Academic resource collection |
| Document links | Reference management |
| Structured events | Downstream data processing |

---

## 🔧 Engineering Decisions

### Why Playwright?

Playwright provides a browser automation interface capable of interacting with JavaScript-driven web applications.

Its features include:

- Dynamic element selection
- Browser lifecycle management
- Persistent browser contexts
- Element visibility monitoring
- Configurable timeouts
- Headless execution

### Why Python Generators?

A research operation may produce information over an extended period.

Python generators allow individual updates to be delivered progressively through the `yield` keyword.

```python
for event in streamer.stream_events():
    process(event)
```

This design allows the event consumer to begin processing before the entire research operation has completed.

### Why DOM-Based Monitoring?

The project investigates how information displayed dynamically in a browser can be transformed into structured events.

DOM monitoring makes it possible to capture different visible content categories through a common processing loop.

The trade-off is increased sensitivity to interface changes.

### Why Separate Messages, Activity and Resources?

Each category serves a different purpose.

| Event Category | Consumer |
|---|---|
| Messages | Response viewer |
| Activity | Progress dashboard |
| Resources | Reference manager |
| Combined Events | Research archive |

Separating these categories makes it easier to build independent consumers and downstream processing components.

---

## 🌍 Potential Applications

The event-streaming architecture could serve as a foundation for several applications, subject to appropriate authorization and service policies.

### Academic Research

- Literature review assistance
- Academic reference organization
- Research topic exploration
- Graduation project preparation

### Data Engineering

- Structured research data collection
- JSON and JSONL processing
- Event-driven data pipelines
- Document organization

### Research Monitoring

- Live progress dashboards
- Research activity visualization
- Source discovery tracking
- Research execution metrics

### Knowledge Management

- Research archives
- Reference management
- Document indexing
- Personal knowledge bases

These applications represent potential extensions of the current prototype.

---

## 🧪 Proposed Testing Strategy

The following scenarios can be used to evaluate the reliability of the application.

| Test Case | Expected Behavior |
|---|---|
| Browser initialization | Browser context opens successfully |
| Prompt submission | Research request is submitted |
| Incremental response | New content is emitted progressively |
| Repeated source | Previously captured URL is filtered |
| Multiple new sources | All newly discovered URLs are collected |
| Missing activity panel | Monitoring continues where possible |
| Response completion | Remaining response content is collected |
| Browser shutdown | Resources are released |
| Follow-up message | Events remain associated with the correct request |
| Empty response | Consumer handles missing content safely |

Automated test coverage and benchmark results are planned improvements.

---

## ⚠️ Current Limitations

The project is an experimental browser automation implementation.

| Limitation | Potential Improvement |
|---|---|
| Dependency on DOM selectors | Centralized and maintainable selector configuration |
| Periodic DOM polling | Event-based DOM observation |
| Text replacement deduplication | Robust incremental text comparison |
| Shared state across requests | Request-specific event state |
| Synchronous execution | Asynchronous architecture |
| Limited exception handling | Structured exceptions and recovery |
| Plain-text logging | Structured JSON logging |
| No event timestamps | Timestamped research events |
| No persistent event database | SQLite or PostgreSQL integration |
| No automated tests | Unit and integration test suites |

The current implementation may miss content when the interface changes, revises existing text or displays research information differently.

Browser automation availability also depends on account permissions and service policies.

---

## 🗺️ Roadmap

### Phase 1 — Core Automation

- [x] Playwright browser integration
- [x] Persistent Firefox context
- [x] Automated prompt submission
- [x] Incremental message extraction
- [x] Visible activity monitoring
- [x] Research resource collection
- [x] URL deduplication
- [x] Generator-based event streaming
- [x] Local event logging
- [x] Interactive follow-up support

### Phase 2 — Reliability and Maintainability

- [ ] Improve incremental text comparison
- [ ] Introduce request-specific state management
- [ ] Add structured error handling
- [ ] Implement configurable polling intervals
- [ ] Improve browser lifecycle management
- [ ] Introduce automated tests using local HTML fixtures
- [ ] Add event timestamps
- [ ] Implement structured logging

### Phase 3 — Data Engineering

- [ ] Native JSON and JSONL export
- [ ] Research metadata extraction
- [ ] Source URL normalization
- [ ] SQLite and PostgreSQL storage
- [ ] Research session history
- [ ] Event processing metrics

### Phase 4 — Application Integration

- [ ] Official API-based research integration
- [ ] REST API using FastAPI
- [ ] Server-Sent Events support
- [ ] WebSocket event delivery
- [ ] Interactive research dashboard
- [ ] Docker containerization
- [ ] Continuous integration pipeline

---

## 🔐 Security and Privacy

Browser automation applications may interact with sensitive account information, research queries and private data.

When using this project:

- Use only accounts and resources you are authorized to access.
- Keep browser profiles outside version control.
- Never commit authentication cookies or browser session archives.
- Avoid storing confidential research content in plain-text logs.
- Review all dependencies and executable files before running them.
- Respect applicable service terms and usage restrictions.
- Prefer supported APIs for production integrations.

Recommended `.gitignore` entries:

```gitignore
# Browser sessions
openai_profile/
openai_profile.zip
cookies.json
storage_state.json

# Logs and research data
log.txt
*.log
research_events.json
research_events.jsonl

# Environment variables
.env
.env.*

# Python
__pycache__/
*.pyc
venv/
.venv/

# Local editor configuration
.vscode/
.idea/
```

---

## 🤝 Contributing

Contributions are welcome in the following areas:

- Browser automation reliability
- Python application architecture
- Event-driven programming
- Structured data extraction
- Automated testing
- Research data visualization
- Official API integrations
- Documentation

### Contribution Workflow

1. Fork the repository.
2. Create a dedicated feature branch.
3. Implement your changes.
4. Add appropriate tests.
5. Update the documentation.
6. Submit a pull request.

```bash
git checkout -b feature/structured-event-logging

git commit -m "Add structured research event logging"

git push origin feature/structured-event-logging
```

---

## 📚 References

- [Python Documentation](https://docs.python.org/3/)
- [Playwright for Python](https://playwright.dev/python/)
- [OpenAI Platform](https://platform.openai.com/)
- [Python Generators](https://docs.python.org/3/howto/functional.html#generators)

---

## 📌 Disclaimer

This is an independent experimental project developed for educational purposes and software engineering research.

It is not affiliated with, endorsed by or maintained by OpenAI.

ChatGPT and OpenAI are trademarks of their respective owners.

Users are responsible for ensuring that their usage complies with applicable service terms, privacy requirements and authorization policies.

---

## 👨‍💻 Author

**Mounir Ait Hammadi**

Data Engineering | Python Development | AI Automation

📍 Agadir, Morocco

[![GitHub](https://img.shields.io/badge/GitHub-Mouniraithammadi-181717?style=for-the-badge&logo=github)](https://github.com/Mouniraithammadi)

---

<div align="center">

**Exploring the intersection of browser automation, artificial intelligence and event-driven data processing.**

⭐ If you find this project useful, consider giving it a star.

</div>

---

**Topics** · [python](https://github.com/topics/python) · [event-streaming](https://github.com/topics/event-streaming) · [retrieval-augmented-generation](https://github.com/topics/retrieval-augmented-generation)
