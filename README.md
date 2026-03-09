# Weather MCP Server

A Python-based **Model Context Protocol (MCP)** server that exposes a custom tool to retrieve real-time weather information for cities using the **Open-Meteo API**.

This server integrates with **MCP-compatible clients such as Claude Desktop**, enabling the LLM to call external APIs and fetch live weather data.

---

## Features

* Retrieve **current temperature and wind speed** for any city
* Convert city names to coordinates using **Geopy (Nominatim)**
* Fetch real-time weather data from the **Open-Meteo API**
* Expose a custom MCP tool `open_weather_app`
* Works with **Claude Desktop via MCP**

---

## Architecture

```
User Prompt
      ↓
Claude Desktop
      ↓
MCP Protocol
      ↓
Python MCP Server
      ↓
Geopy (Nominatim)
      ↓
Open-Meteo Weather API
      ↓
Weather Response
```

---

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd weathermcp
```

### 2. Install dependencies

Using requirements file:

```bash
pip install -r requirements.txt
```

Or install using the project setup:

```bash
pip install .
```

---

## Running the MCP Server

Start the MCP server using:

```bash
python main.py
```

The server communicates via **stdio**, which allows MCP clients such as **Claude Desktop** to invoke the weather tool.

---

## MCP Tool: `open_weather_app`

### Description

Fetches current weather information for a specified city.

### Parameters

| Parameter | Type   | Required | Description      |
| --------- | ------ | -------- | ---------------- |
| location  | string | Yes      | Name of the city |

Example input:

```
{
  "location": "Delhi"
}
```

---

## Example Output

```
Weather for New Delhi, Delhi, India
Temperature: 32.2°C
Wind Speed: 8.8 km/h
```

---

## Example Prompt (Claude Desktop)

```
Use the open_weather_app tool to get weather for Delhi.
```

---

## Dependencies

* **mcp[cli]** — Model Context Protocol SDK
* **geopy** — Geocoding library (Nominatim)
* **requests** — HTTP requests for weather API

---

## Use Cases

* Building **Agentic AI tools**
* Connecting LLMs with **real-time APIs**
* Learning **Model Context Protocol development**
* Creating AI assistants with external tool integrations

---

## Future Improvements

* Add **weather forecast support**
* Add **multiple MCP tools**
* Deploy MCP server to **cloud environments**
* Integrate with additional APIs

---

## License

MIT License
