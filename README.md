
# MCP Weather Server

## Overview

MCP Weather Server is a Python-based **Model Context Protocol (MCP) server** that integrates with the Open-Meteo API to provide real-time weather data to language models.

The project demonstrates how MCP servers can extend LLM capabilities by enabling interaction with external APIs through structured components like tools, resources, and prompts.

This system allows LLMs to fetch live weather data and convert it into meaningful, human-readable insights.

## Implementation Details

### 🔹 Development & Architecture

* Built and deployed a Model Context Protocol (MCP) server using FastMCP
* Designed modular components including:
  * Tools for executing API calls
  * Resources for structured data exposure
  * Prompts for reusable workflows

* Integrated real-time weather data using the Open-Meteo API
* Enabled smooth interaction between LLMs and external APIs

### 🔹 Integration & Testing

* Integrated the MCP server with Claude Desktop for real-world testing
* Used MCP Inspector to:
  * Debug tools
  * Inspect responses
  * Validate API outputs

* Tested tool execution using live latitude and longitude inputs
* Ensured reliable performance across different environments

## How It Works

1. User requests for the weather information
2. One of the MCP tools is triggered:
   * `get_current_weather`
   * `get_forecast`
   * `get_location`
3. Server calls Open-Meteo API
4. API returns structured JSON weather/location data
5. MCP server processes and returns formatted output
6. LLM converts the result into human-readable insights

