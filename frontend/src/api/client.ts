import type {
  SimulationRequest,
  SimulationResponse,
  SystemParams,
  SystemProperties,
} from "../types/simulation";

const BASE = import.meta.env.VITE_API_BASE_URL ?? "http://127.0.0.1:8000";

async function requestJson<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${BASE}${path}`, init);
  if (!response.ok) {
    const body = await response.text();
    throw new Error(
      `${init?.method ?? "GET"} ${path} → ${response.status}: ${body}`
    );
  }
  return response.json() as Promise<T>;
}

export function getHealth(): Promise<{ status: string }> {
  return requestJson("/health");
}

export function postProperties(params: SystemParams): Promise<SystemProperties> {
  return requestJson("/system/properties", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(params),
  });
}

export function postSimulate(
  body: SimulationRequest
): Promise<SimulationResponse> {
  return requestJson("/simulate", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
}
