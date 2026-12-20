export type ForceConfig =
  | { mode: "free" }
  | { mode: "step"; F0: number; t_step: number }
  | { mode: "harmonic"; F0: number; omega: number; phase: number }
  | { mode: "impulse"; J: number; t_hit: number; duration: number };

export interface SimulationRequest {
  m: number;
  k: number;
  c: number;
  x0: number;
  v0: number;
  t_start: number;
  t_end: number;
  n_points: number;
  force: ForceConfig;
}

export interface SimulationResponse {
  t: number[];
  x: number[];
  v: number[];
  omega_n: number;
  zeta: number;
  peak_time: number;
  overshoot: number;
  settling_time: number | null;
  applied_force: ForceConfig;
}

export interface SystemParams {
  m: number;
  k: number;
  c: number;
}

export interface SystemProperties {
  omega_n: number;
  zeta: number;
}
